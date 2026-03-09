# modules/profiles/user_profile_model.py 

from pydantic import BaseModel , model_validator


class CameraInfo(BaseModel):
    Make  : str 
    Model : str 
    SerialNumber : str | None = None
    ExifVersion  : str | None = None

class DateTimeInfo(BaseModel):
    DateTimeOriginal : str 
    CreateDate : str | None = None
    ModifyDate : str | None = None
    TimeZone : str | None = None 

    @model_validator(mode="before")
    def set_dates(cls,values):
        if not values.get('CreateDate'):
            values['CreateDate'] = values.get('DateTimeOriginal')
        return values
    
class GPSInfo(BaseModel):
    GPSLatitude: str
    GPSLatitudeRef: str | None = None
    GPSLongitude: str
    GPSLongitudeRef: str | None = None

class Profile(BaseModel):
    ProfileName: str
    ProfileDescription : str | None = None
    Platform: str | None = None
    CameraData: CameraInfo | None = None
    DateTimeData : DateTimeInfo | None = None
    GPSData: GPSInfo | None = None


    @model_validator(mode='after')
    def check_all_not_none(cls, values):
        if any([
            values.CameraData is not None,
            values.DateTimeData is not None,
            values.GPSData is not None
        ]):
            return values
        raise ValueError("This profile must contain at least one of: CameraData, DateTimeData, or GPSData")