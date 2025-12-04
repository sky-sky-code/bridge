import uuid

from fastapi import APIRouter

from db.db import DBSessionDep
from db.schemas.flow import TapFlowAddUpdateSchema, TargetFlowAddUpdateSchema, TapBindTargetFlowSchema
from service.models import TapFlowService, TargetFlowService

routers = APIRouter(prefix='/flow', tags=['flow'])


@routers.post('/tap/')
async def add_tap(tap_flow: TapFlowAddUpdateSchema, session: DBSessionDep):
    return await TapFlowService(session).add_one(tap_flow.model_dump())


@routers.post('/tap/bind/target/')
async def tap_bind_target(tap_bind_target_: TapBindTargetFlowSchema, session: DBSessionDep):
    return await TapFlowService(session).bind_target_flow(tap_bind_target_.model_dump())


@routers.post('/target/')
async def add_target(target_flow: TargetFlowAddUpdateSchema, session: DBSessionDep):
    return await TargetFlowService(session).add_one(target_flow.model_dump())
