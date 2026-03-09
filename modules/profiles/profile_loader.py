# modules/profile/profile_loader.py

import os 

from modules.profiles.user_profile_model import Profile
from configs import PROFILES_PATH , TAGS_GROUPS

class ProfileLoader:
    @staticmethod
    def load(profile_name : str) -> Profile : 

        abs_profile_path = os.path.abspath(profile_name)

        if os.path.isfile(abs_profile_path) and abs_profile_path.endswith(".json"): 
            return Profile.parse_file(abs_profile_path)
        
        if not profile_name.endswith(".json") :
            profile_name = profile_name + ".json"

        profile_file_path = os.path.join(PROFILES_PATH,profile_name)

        if not os.path.isfile(profile_file_path) : 
            raise ValueError(
                f"❌ No profile found with name '{profile_name}' in Profiles folder.\n"
                f"🔍 If you're passing a path, please make sure it is an **absolute or correct relative path** to a .json file."
            )
            
        return Profile.parse_file(profile_file_path)
    
    @staticmethod
    def profile_data_to_write(profile : Profile) -> dict:
        profile_dict = profile.dict()
        data = {}

        for data_set in profile_dict.values() :
            if not isinstance(data_set,dict): 
                continue
            for key , value in data_set.items() :
                group = TAGS_GROUPS.get(key)
                
                if not group is None : 
                    data[f"{group}:{key}"] = value
                else : 
                    data[key] = value
                    
        return data