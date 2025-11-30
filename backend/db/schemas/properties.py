from typing import Union

from pydantic import BaseModel, model_serializer

from db.models import TapPropertiesType, TargetPropertiesType


class ExtraPropertiesDB(BaseModel):
    host_port: str
    database: str
    username: str
    password: str

    @model_serializer(mode='plain')
    def transform_data(self):
        host, port = self.host_port.split(':')
        sqlalchemy_url = f"postgresql://{self.username}:{self.password}@{host}:{port}/{self.database}"
        return {
            "database": self.database,
            "dates_as_string": False,
            "default_replication_method": "FULL_TABLE",
            "host": host,
            "port": port,
            "sqlalchemy_url": sqlalchemy_url,
            "user": self.username
        }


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
