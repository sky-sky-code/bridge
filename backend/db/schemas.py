from typing import Union

from pydantic import BaseModel

from .models import ConnectorsType, TargetSystemType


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


class ConnectorDB(BaseModel):
    type: ConnectorsType
    extra_properties: ExtraPropertiesDB


class ConnectorS3(BaseModel):
    type: str = 's3'
    extra_properties: ExtraPropertiesS3


class ConnectorBitrix(BaseModel):
    type: str = 'bitrix'
    extra_properties: ExtraPropertiesBITRIX


ConnectorsSchema = Union[ConnectorDB, ConnectorS3, ConnectorBitrix]


class TargetSystemDBSchema(BaseModel):
    type: TargetSystemType
    extra_properties: ExtraPropertiesDB
