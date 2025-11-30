import enum

from .db import Base

from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, JSON


class TapType(str, enum.Enum):
    ORACLE = 'oracle'
    POSTGRES = 'postgres'
    MYSQL = 'mysql'
    API = 'api'
    BITRIX = 'bitrix'
    S3 = 's3'


class Tap(Base):
    __tablename__ = 'connectors'

    type: Mapped[TapType] = mapped_column(String(16))
    extra_properties: Mapped[JSON] = mapped_column(JSON)


class TargetSystemType(enum.Enum):
    ORACLE = 'oracle'
    POSTGRES = 'postgres'
    MYSQL = 'mysql'


class TargetSystem(Base):
    __tablename__ = 'target_system'

    type: Mapped[TargetSystemType] = mapped_column(String(16))
    extra_properties: Mapped[JSON] = mapped_column(JSON)
