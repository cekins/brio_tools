from pathlib import Path

BRIO_DIR_NAME = 'BrioVAD'

BRIO_FILE_EXT = '.brio'


def get_brio_vad_path(usb_path: Path):
    brio_dir_path = usb_path / BRIO_DIR_NAME
    if not brio_dir_path.exists():
        raise RuntimeError('BrioVAD folder not found in USB')
    return brio_dir_path


def get_loaded_install(usb_path: Path):
    brio_dir_path = get_brio_vad_path(usb_path)

    file_paths = set()
    for file_path in brio_dir_path.iterdir():
        if file_path.suffix != BRIO_FILE_EXT or not file_path.is_file():
            raise RuntimeError('Unknown file in BrioVAD folder')
        file_paths.add(file_path)

    return file_paths


def is_build(entry_path: Path):
    return entry_path.is_file() and entry_path.suffix == BRIO_FILE_EXT


def get_loaded_builds(usb_path: Path):
    return [build_path.name for build_path in (usb_path / BRIO_DIR_NAME).glob('*')]
