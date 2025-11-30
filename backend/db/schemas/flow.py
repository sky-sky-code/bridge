import uuid

from pydantic import BaseModel


class TapFlowAddUpdateSchema(BaseModel):
    name: str
    tap_properties_id: uuid.UUID


class TapFlowBindTargetFlow(BaseModel):
    pass
