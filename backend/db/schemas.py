from typing import Union

from pydantic import BaseModel

from .models import TapType, TargetSystemType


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


class TapDB(BaseModel):
    type: TapType
    extra_properties: ExtraPropertiesDB


class TapS3(BaseModel):
    type: str = 's3'
    extra_properties: ExtraPropertiesS3


class TapBitrix(BaseModel):
    type: str = 'bitrix'
    extra_properties: ExtraPropertiesBITRIX


TapSchema = Union[TapDB, TapS3, TapBitrix]


class TargetSystemDBSchema(BaseModel):
    type: TargetSystemType
    extra_properties: ExtraPropertiesDB
