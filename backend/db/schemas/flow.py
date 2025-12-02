import uuid

from pydantic import BaseModel


class TapFlowAddUpdateSchema(BaseModel):
    name: str
    select: list
    tap_properties_id: uuid.UUID


class TargetFlowAddUpdateSchema(BaseModel):
    name: str
    target_properties_id: uuid.UUID
