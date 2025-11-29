import enum

from .db import Base

from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, JSON


class ConnectorsType(str, enum.Enum):
    ORACLE = 'oracle'
    POSTGRES = 'postgres'
    MYSQL = 'mysql'
    API = 'api'
    BITRIX = 'bitrix'
    S3 = 's3'


class Connectors(Base):
    __tablename__ = 'connectors'

    type: Mapped[ConnectorsType] = mapped_column(String(16))
    extra_properties: Mapped[JSON] = mapped_column(JSON)


class TargetSystemType(enum.Enum):
    ORACLE = 'oracle'
    POSTGRES = 'postgres'
    MYSQL = 'mysql'


class TargetSystem(Base):
    __tablename__ = 'target_system'

    type: Mapped[TargetSystemType] = mapped_column(String(16))
    extra_properties: Mapped[JSON] = mapped_column(JSON)
