from typing import Union

from pydantic import BaseModel

from .models import TapPropertiesType, TargetPropertiesType


class ExtraPropertiesDB(BaseModel):
    host_port: str
    database: str
    username: str
    password: str


class ExtraPropertiesS3(BaseModel):
    host_port: str
    bucket_name: str
    access_key: str
    secret_key: str


class ExtraPropertiesBITRIX(BaseModel):
    endpoint: str


class TapPropertiesDB(BaseModel):
    type: TapPropertiesType
    extra_properties: ExtraPropertiesDB


class TapPropertiesS3(BaseModel):
    type: str = 's3'
    extra_properties: ExtraPropertiesS3


class TapPropertiesBitrix(BaseModel):
    type: str = 'bitrix'
    extra_properties: ExtraPropertiesBITRIX


TapPropertiesSchema = Union[TapPropertiesDB, TapPropertiesBitrix, TapPropertiesS3]


class TargetPropertiesDBSchema(BaseModel):
    type: TargetPropertiesType
    extra_properties: ExtraPropertiesDB
