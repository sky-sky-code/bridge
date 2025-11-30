import enum
import uuid

from .db import Base

from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, JSON, ForeignKey


class TapPropertiesType(str, enum.Enum):
    ORACLE = 'oracle'
    POSTGRES = 'postgres'
    MYSQL = 'mysql'
    API = 'api'
    BITRIX = 'bitrix'
    S3 = 's3'


class TapProperties(Base):
    __tablename__ = 'tap_properties'

    type: Mapped[TapPropertiesType] = mapped_column(String(16))
    extra_properties: Mapped[JSON] = mapped_column(JSON)

    tap_flows: Mapped[list["TapFlow"]] = relationship(back_populates="tap_properties")


class TargetPropertiesType(str, enum.Enum):
    ORACLE = 'oracle'
    POSTGRES = 'postgres'
    MYSQL = 'mysql'


class TargetProperties(Base):
    __tablename__ = 'target_properties'

    type: Mapped[TargetPropertiesType] = mapped_column(String(16))
    extra_properties: Mapped[JSON] = mapped_column(JSON)


class TapFlow(Base):
    __tablename__ = 'tap_flow'

    name: Mapped[str] = mapped_column(String(128))
    tap_properties_id: Mapped[uuid.UUID] = mapped_column(ForeignKey('tap_properties.uid'))

    tap_properties: Mapped["TapProperties"] = relationship(back_populates="tap_flows", lazy='joined')
    target_flow: Mapped[list["TargetFlow"]] = relationship(back_populates="tap_flows", lazy='joined')


class TargetFlow(Base):
    __tablename__ = 'target_flow'

    name: Mapped[str] = mapped_column(String(128))
    target_properties_id: Mapped[uuid.UUID] = mapped_column(ForeignKey('target_properties.uid'))
    tap_flow_id: Mapped[uuid.UUID] = mapped_column(ForeignKey('tap_flow.uid'), nullable=True)
    
    tap_flows: Mapped["TapFlow"] = relationship(back_populates="target_flow", lazy='joined')
