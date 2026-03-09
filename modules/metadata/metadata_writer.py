# modules/metadata/metadata_writer.py 

import re
import exiftool

from configs import EXIFTOOL_EXECUTABLE 

class MetaDataWriter:
    def __init__(self,file):
        self.file = file
    
    def _check_resault(self,result) -> bool:
        return not re.match(r'\d+ image files updated',result) is None

    def write_tags(self,tags : dict) -> bool : 
        with exiftool.ExifTool(executable=EXIFTOOL_EXECUTABLE) as et : 
            command = ['-overwrite_original']
            tags_command = [f'-{tag}="{value}"' for tag , value in tags.items()]
            
            command = command + tags_command
            result = et.execute(*command,self.file)
        
        return self._check_resault(result) , result
    
    def write_tags_in_many():
        ...