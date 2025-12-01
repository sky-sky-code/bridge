from uuid import UUID

from fastapi import APIRouter, Request

from db.db import DBSessionDep
from db.schemas.properties import TargetPropertiesDBSchema
from service.models import TargetPropertiesService


routers = APIRouter(prefix='/targets', tags=['targets-properties'])


@routers.get('/')
async def list(session: DBSessionDep):
    return await TargetPropertiesService(session).get_all()


@routers.get('/<uuid:uuid>/')
async def detail(uuid: UUID, session: DBSessionDep):
    return await TargetPropertiesService(session).get_by_uid(uuid)


@routers.post('/add/')
async def add(target_system: TargetPropertiesDBSchema, session: DBSessionDep):
    return await TargetPropertiesService(session).add_one(target_system.model_dump())


@routers.delete('/delete/')
async def delete(request: Request):
    pass


@routers.patch('/update/')
async def patch(request: Request):
    pass
