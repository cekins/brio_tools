"""
This script extracts a .brio file found in <flash drive>/BrioVAD so that the contents can be manipulated for test
purposes. It can then be run again to rezip the dir back to a .brio
"""

import shutil
import usb
import files

from pathlib import Path

_ZIP_EXT = '.zip'


def dir_to_brio(dir_path: Path):
    """Converts directory to brio zip"""
    # make zip
    zip_path_str = shutil.make_archive(dir_path.as_posix(), 'zip', dir_path)
    zip_path = Path(zip_path_str)

    # rename zip
    brio_name = dir_path.name + files.BRIO_FILE_EXT
    zip_path.rename(dir_path.with_name(brio_name))

    # delete original directory
    shutil.rmtree(dir_path)


def brio_to_dir(brio_path: Path):
    """Converts brio zip to directory"""
    # rename brio to zip
    zip_path = brio_path.with_suffix(_ZIP_EXT)
    brio_path.rename(zip_path)

    # unpack zip
    shutil.unpack_archive(zip_path, zip_path.with_suffix(''))

    # delete zip
    zip_path.unlink()


def get_brio_file_path(brio_vad_path: Path):
    entries = [entry for entry in brio_vad_path.iterdir()]

    # check for right number of files
    if len(entries) > 1:
        raise RuntimeError('BrioVAD dir contains multiple files')
    if not entries:
        raise RuntimeError('BrioVAD dir does not contain files')
    return entries.pop()


def main():
    # find usb drive
    usb_path = usb.get_usb_drive()
    brio_vad_path = files.get_brio_vad_path(usb_path)
    entry_path = get_brio_file_path(brio_vad_path)

    # if file is dir, zip it back to .brio
    if entry_path.is_dir():
        dir_to_brio(entry_path)
    # if file is .brio, unzip it to dir
    elif entry_path.is_file() and entry_path.suffix == files.BRIO_FILE_EXT:
        brio_to_dir(entry_path)
    else:
        raise RuntimeError('Unknown file type in BrioVAD dir')


if __name__ == '__main__':
    main()
