from uuid import UUID

from fastapi import APIRouter

from db.db import DBSessionDep
from db.schemas import TapPropertiesSchema
from service.models import TapPropertiesService

routers = APIRouter(prefix='/tap', tags=['Connectors'])


@routers.get('/')
async def list(session: DBSessionDep):
    return await TapPropertiesService(session).get_all()


@routers.get('/<uuid:uuid>/', response_model=TapPropertiesSchema)
async def detail(uuid: UUID, session: DBSessionDep):
    return TapPropertiesService(session).get_by_uid(uuid)


@routers.post('/add', response_model=TapPropertiesSchema)
async def add(tap_properties: TapPropertiesSchema, session: DBSessionDep):
    return await TapPropertiesService(session).add_one(tap_properties.model_dump())


@routers.delete('/delete/<uuid:uuid>/')
async def delete(uuid: UUID, session: DBSessionDep):
    await TapPropertiesService(session).delete_by_uid(uuid)
    return 'ok'


@routers.patch('/update/<uuid:uuid>/', response_model=TapPropertiesSchema)
async def patch(tap_properties: TapPropertiesSchema, uuid: UUID, session: DBSessionDep):
    return await TapPropertiesService(session).update_one(uuid, tap_properties.model_dump())
