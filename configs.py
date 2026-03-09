# configs.py 

import os 

# {General Configs}

# Please Use Absolute Path Or Use The Tool Path With OS JOIN If You Need 
TOOL_PATH     = os.path.dirname(os.path.abspath(__file__))
PROFILES_PATH = os.path.join(TOOL_PATH,"Profiles")

""" 
This The Executable Command You Used To Run exiftool On Your Terminal 
"""
EXIFTOOL_EXECUTABLE = "exiftool"

# {Tech Configs}

# Supported Images Extensions
IMAGE_EXTENSIONS = [
    ".jpg", ".jpeg",        
    ".tiff", ".tif",         
    ".webp",                 
    ".png",                 
    ".gif",                  
    ".bmp",                  
    ".heic", ".heif",        
    ".raw", ".cr2", ".nef", 
    ".orf", ".sr2", ".arw", 
    ".dng",                
    ".psd",                  
    ".3fr", ".mef", ".raf" 
]

# Default Grops To Our Tags 
TAGS_GROUPS = {
    # Camera Tags 
    "Make" : "EXIF",
    "Model": "EXIF",
    "SerialNumber" : "EXIF" ,
    "ExifVersion" : "EXIF" , 
    
    # Date Data
    "DateTimeOriginal" : "EXIF" ,
    "ModifyDate" : "File" ,
    "CreateDate" : "File",
    "TimeZone" : "Composite",
    
    # GPS Data 
    "GPSLatitude" : "GPS" ,
    "GPSLatitudeRef" : "GPS" ,
    "GPSLongitude" : "GPS" ,
    "GPSLongitudeRef" : "GPS" ,
}

######################################################################333
cam_icon = """ 
 _n_|_|_,_
|===.-.===|
|  ((_))  |
'==='-'==='
"""