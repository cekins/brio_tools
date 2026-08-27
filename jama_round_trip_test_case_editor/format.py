_METADATA = {
    'api_id': "API-ID",
    'version': "Version #",
    'has_children': "Has Children",
    'indent': 'Indent',
    'heading': "Heading",
    'name': 'Name'
}
_STEP_DATA = {
    'action': 'Step Action',
    'expected_result': 'Step Expected Result',
    'notes': 'Step Notes'
}
_STEP_NUM = 'Step #'


def expand_template_steps(template: dict):
    new_steps = []

    # find steps needing expansion
    for step in template['steps']:

        # expand duplicate steps
        if 'duplicates' in step:
            new_steps.extend(_expand_step(step))

        # use other steps as-is
        else:
            new_steps.append(step)

    # replace old steps with new steps
    template['steps'] = new_steps


def _expand_step(step: dict) -> list:
    new_steps = []

    # iterate over value combinations
    for value_row in step['values']:

        # iterate over duplicate steps
        new_steps_set = []
        for duplicate_step in step['duplicates']:

            # iterate over values
            new_step = duplicate_step.copy()
            for field, value in zip(step['fields'], value_row):

                # iterate over step_keys:
                for step_key in _STEP_DATA:
                    new_step[step_key] = new_step[step_key].replace(field, value)

            # append new step
            new_steps_set.append(new_step)

        # append steps set
        new_steps.extend(new_steps_set)

    return new_steps


def expanded_template_to_test_case(expanded_template: dict):
    """TODO"""
    # test case starts with headers
    test_case = [list(_METADATA.values()) + [_STEP_NUM] + list(_STEP_DATA.values())]

    # create line base
    line_base = [expanded_template[metadata_key] for metadata_key in _METADATA]

    # iterate over steps
    step_num = 1
    for step in expanded_template['steps']:
        new_line = line_base + [step_num] + [step[key] for key in _STEP_DATA]
        step_num += 1
        test_case.append(new_line)

    return test_case
