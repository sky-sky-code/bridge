from uuid import UUID

from fastapi import APIRouter, Request

from db.db import DBSessionDep
from db.schemas import TargetSystemDBSchema
from service.models import TargetSystemService


routers = APIRouter(prefix='/targets', tags=['targets'])


@routers.get('/')
async def list(request: Request):
    pass


@routers.get('/<uuid:uuid>/')
async def detail(uuid: UUID, session: DBSessionDep):
    return await TargetSystemService(session).get_by_uid(uuid)


@routers.post('/add')
async def add(target_system: TargetSystemDBSchema, session: DBSessionDep):
    return await TargetSystemService(session).add_one(target_system)


@routers.delete('/delete')
async def delete(request: Request):
    pass


@routers.patch('/update')
async def patch(request: Request):
    pass
