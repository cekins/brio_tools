import tomllib
import openpyxl
import format
from pathlib import Path

TEMPLATES_PATH = Path('templates')
TEST_CASES_PATH = Path('test_cases')

TEMPLATE_EXT = '.toml'
XLSX_EXT = '.xlsx'


def get_template_paths() -> list[Path]:
    """gets all dict templates of test cases"""
    return (entry for entry in TEMPLATES_PATH.iterdir() if entry.suffix == TEMPLATE_EXT)


def load_template(template_path: Path) -> dict:
    with template_path.open('rb') as fp:
        return tomllib.load(fp)


def write_test_case_to_excel(test_case: list[list], excel_file_path: Path) -> None:
    workbook = openpyxl.Workbook()
    worksheet = workbook.active

    for row in test_case:
        worksheet.append(row)

    workbook.save(excel_file_path)


def main():
    # get each template
    for template_path in get_template_paths():
        template = load_template(template_path)

        # process test cases
        try:
            format.expand_template_steps(template)
            test_case = format.expanded_template_to_test_case(template)
        except KeyError as key_error:
            raise RuntimeError(f'Failed to parse template {template_path}') from key_error

        # save excel files
        excel_file_path = TEST_CASES_PATH / (template_path.stem + XLSX_EXT)
        write_test_case_to_excel(test_case, excel_file_path)


if __name__ == '__main__':
    main()
