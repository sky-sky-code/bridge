import enum
import uuid

from .db import Base

from sqlalchemy.orm import Mapped, relationship, mapped_column
from sqlalchemy import String, JSON, ForeignKey, UUID


class TapPropertiesType(str, enum.Enum):
    ORACLE = 'oracle'
    POSTGRES = 'postgres'
    MYSQL = 'mysql'
    API = 'api'
    BITRIX = 'bitrix'
    S3 = 's3'


class TapProperties(Base):
    __tablename__ = 'tap_properties'
    uid: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)

    type: Mapped[TapPropertiesType] = mapped_column(String(16))
    extra_properties: Mapped[JSON] = mapped_column(JSON)

    tap_flows: Mapped[list["TapFlow"]] = relationship(back_populates="tap_properties")


class TargetPropertiesType(str, enum.Enum):
    ORACLE = 'oracle'
    POSTGRES = 'postgres'
    MYSQL = 'mysql'


class TargetProperties(Base):
    __tablename__ = 'target_properties'
    uid: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)

    type: Mapped[TargetPropertiesType] = mapped_column(String(16))
    extra_properties: Mapped[JSON] = mapped_column(JSON)

    target_flow: Mapped[list["TargetFlow"]] = relationship(back_populates="target_properties")


class TapTargetFlowAssociation(Base):
    """Класс ассоциации для связи TapFlow и TargetFlow с дополнительными полями"""
    __tablename__ = "tap_target_flow_association"

    # Отношения
    tap_flow_id: Mapped[UUID] = mapped_column(UUID, ForeignKey('tap_flow.uid'), primary_key=True)
    target_flow_id: Mapped[UUID] = mapped_column(UUID, ForeignKey('target_flow.uid'), primary_key=True)

    # tap_flow: Mapped["TapFlow"] = relationship(back_populates="target_flow_associations")
    # target_flow: Mapped["TargetFlow"] = relationship(back_populates="tap_flow_associations")

    interval: Mapped[str] = mapped_column(String(50), nullable=True)


class TapFlow(Base):
    __tablename__ = 'tap_flow'
    uid: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)

    name: Mapped[str] = mapped_column(String(128), unique=True)
    select: Mapped[dict] = mapped_column(JSON, nullable=True)
    tap_properties_id: Mapped[uuid.UUID] = mapped_column(ForeignKey('tap_properties.uid'))

    target_flows: Mapped[list["TargetFlow"]] = relationship(
        secondary='tap_target_flow_association', back_populates="tap_flows", lazy='selectin')

    tap_properties: Mapped["TapProperties"] = relationship(back_populates="tap_flows", lazy='joined')


class TargetFlow(Base):
    __tablename__ = 'target_flow'
    uid: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)

    name: Mapped[str] = mapped_column(String(128), unique=True)
    target_properties_id: Mapped[uuid.UUID] = mapped_column(ForeignKey('target_properties.uid'))

    tap_flows: Mapped[list["TapFlow"]] = relationship(
        secondary='tap_target_flow_association', back_populates="target_flows", lazy='selectin')

    target_properties: Mapped["TargetProperties"] = relationship(back_populates="target_flow", lazy='joined')
