from typing import Union

from pydantic import BaseModel, model_serializer

from .models import TapPropertiesType, TargetPropertiesType


class ExtraPropertiesDB(BaseModel):
    host_port: str
    database: str
    username: str
    password: str

    @model_serializer
    def transform_data(self):
        base_data = self.model_dump()
        host, port = base_data['host_port'].split(':')
        sqlalchemy_url = f"postgresql://{base_data["username"]}:{base_data["password"]}@{host}:{port}/{base_data["database"]}"
        return {
            "database": base_data["database"],
            "dates_as_string": False,
            "default_replication_method": "FULL_TABLE",
            "host": host,
            "port": port,
            "sqlalchemy_url": sqlalchemy_url,
            "user": base_data["username"]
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

    @model_serializer
    def transform_data(self):
        base_data = self.model_dump()
        host, port = base_data['host_port'].split(':')
        sqlalchemy_url = f"postgresql://{base_data["username"]}:{base_data["password"]}@{host}:{port}/{base_data["database"]}"
        return {
            "host": host,
            "port": port,
            "user": base_data["username"],
            "password": base_data["password"],
            "sqlalchemy_url": sqlalchemy_url,
            "database": base_data["database"],
            "default_target_schema": "public"
        }
