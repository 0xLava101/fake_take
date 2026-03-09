# modules/metadata/metadata_reader.py

import exiftool

from configs import EXIFTOOL_EXECUTABLE 

class MetaDataReader:
    def __init__(self,file):
        self.file = file
    
    def read_all_data(self) -> dict:
        with exiftool.ExifTool(executable=EXIFTOOL_EXECUTABLE) as et : 
            metadata = et.execute_json(self.file)
        return metadata[0]
    
    def read_one_tag(self,tag_name : str):
        with exiftool.ExifTool(executable=EXIFTOOL_EXECUTABLE) as et : 
            metadata = et.execute_json(f"-{tag_name}",self.file)
            tag_data = metadata[0].get(tag_name)
        return tag_data