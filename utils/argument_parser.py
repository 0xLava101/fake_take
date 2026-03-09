# utils/argument_parser.py 

import argparse
from pathlib import Path

class ArgsParser:
    def __init__(self):
        self.parser = argparse.ArgumentParser(
            prog="FakeTake",
            description="This tool is used to edit images' EXIF data using custom profiles.",
            epilog="Make sure to check the result files and manually edit anything necessary using tools like ExifTool.",
            formatter_class=argparse.RawTextHelpFormatter
        )
        self.parser.add_argument(
            "--profile",
            required=True,
            type=str,
            help="Profile Name If Profile In Profiles Default Path Or Profile Path If It Is External Json File"
        )
        group = self.parser.add_mutually_exclusive_group(required=True)
        group.add_argument(
            "--image",
            type=Path,
            help="This Is Image Path You Want Change It's Exif Data"
        )
        group.add_argument(
            "--images-path",
            type=Path,
            help="This Is Path We Will Change Exif Data Of All Images"
        ) 
        self.parser.add_argument(
            '--recurse',
            action='store_true',
            default=False,
            help="If set, the tool will recursively process images in subdirectories."
        )
    
    def get_args(self):     
        return self.parser.parse_args()