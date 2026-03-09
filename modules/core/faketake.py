# modules/core/faketake.py

from modules.profiles.profile_loader import ProfileLoader
from modules.metadata.metadata_writer import MetaDataWriter

from utils.console_manager import ConsoleManager

from configs import IMAGE_EXTENSIONS

class FakeTake:
    def __init__(self,args):
        self.console = ConsoleManager()
        self.args = args

    def get_path(self):
        """ 
        return (path_type , abs_path )
        path_type values : 
            0 : dir 
            1 : file
        """
        path = self.args.image or self.args.images_path 
        
        if not path.exists():
            raise ValueError("This Path Not Exists !")
        
        if path.is_dir(): 
            return (0 , str(path.resolve()))
        
        if path.is_file():
            if not path.suffix in IMAGE_EXTENSIONS :
                raise ValueError("This File Extension Not Supported Check 'IMAGE_EXTENSIONS' On 'configs.py' File")
            
            return (1 , str(path.resolve()))
        
        raise ValueError("Path is neither a file nor a directory!")
    
    def run(self):
        self.console.print_logo()

        profile = ProfileLoader.load(self.args.profile)
        
        self.console.print_message(
            type='succes',
            msg="Profile Loaded :white_check_mark:",
            start='\n'
        )
        self.console.print_profile_data(profile)

        if not self.console.get_accept("\nThe Tool Will Edit The Original Files You Chose") : 
            self.console.print_message('succes','Ok Bye ..',start='\n')
            return

        path_type , path = self.get_path()

        meta_data_writer = MetaDataWriter(path)
        tags_to_write = ProfileLoader.profile_data_to_write(profile)

        if path_type == 0: 
            ...

        if path_type == 1:
            self.console.print_message('info',"Starting Edit Image File",start='\n',end='')
            
            resualt , output = meta_data_writer.write_tags(tags_to_write)
            
            if resualt : 
                self.console.print_message('succes',f"Image Edit Done With Profile '{profile.ProfileName}'")
                self.console.print_message('warnn',"Check The Final Out File With Exiftool Before Use It",end='')

            else :
                self.console.print_message('error','Error On Edit Image Data !')