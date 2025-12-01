import uuid

from fastapi import APIRouter

from db.db import DBSessionDep
from db.schemas.flow import TapFlowAddUpdateSchema, TargetFlowAddUpdateSchema
from service.models import TapFlowService, TargetFlowService

routers = APIRouter(prefix='/flow', tags=['flow'])


@routers.post('/tap/')
async def add_tap(tap_flow: TapFlowAddUpdateSchema, session: DBSessionDep):
    return await TapFlowService(session).add_one(tap_flow.model_dump())


@routers.post('/<tap_uuid:uuid>/bind/<target_uuid>/')
async def tap_bind_target(tap_uuid: uuid.UUID, target_uuid: uuid.UUID, session: DBSessionDep):
    return await TapFlowService(session).bind_target_flow(tap_uuid, target_uuid)


@routers.post('/target/')
async def add_target(target_flow: TargetFlowAddUpdateSchema, session: DBSessionDep):
    return await TargetFlowService(session).add_one(target_flow.model_dump())
