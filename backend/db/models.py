import enum
import uuid

from .db import Base

from sqlalchemy.orm import Mapped, relationship, mapped_column
from sqlalchemy import String, JSON, ForeignKey, Column, Table, UUID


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

    target_flow: Mapped[list["TargetFlow"]] = relationship(back_populates="target_properties")


tap_target_flow_association = Table(
    'tap_target_flow_association',
    Base.metadata,
    Column('tap_flow_id', UUID, ForeignKey('tap_flow.uid'), primary_key=True),
    Column('target_flow_id', UUID, ForeignKey('target_flow.uid'), primary_key=True)
)


class TapFlow(Base):
    __tablename__ = 'tap_flow'

    name: Mapped[str] = mapped_column(String(128), unique=True)
    select: Mapped[dict] = mapped_column(JSON, nullable=True)
    tap_properties_id: Mapped[uuid.UUID] = mapped_column(ForeignKey('tap_properties.uid'))
    target_flows: Mapped[list["TargetFlow"]] = relationship(secondary="tap_target_flow_association",
                                                            back_populates="tap_flows", lazy='selectin')
    tap_properties: Mapped["TapProperties"] = relationship(back_populates="tap_flows", lazy='joined')


class TargetFlow(Base):
    __tablename__ = 'target_flow'

    name: Mapped[str] = mapped_column(String(128), unique=True)
    target_properties_id: Mapped[uuid.UUID] = mapped_column(ForeignKey('target_properties.uid'))

    tap_flows: Mapped[list["TapFlow"]] = relationship(secondary='tap_target_flow_association',
                                                      back_populates="target_flows")

    target_properties: Mapped["TargetProperties"] = relationship(back_populates="target_flow", lazy='joined')
