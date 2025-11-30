from uuid import UUID

from fastapi import APIRouter

from db.db import DBSessionDep
from db.schemas import TapSchema
from service.models import TapService

routers = APIRouter(prefix='/tap', tags=['Connectors'])


@routers.get('/')
async def list(session: DBSessionDep):
    return await TapService(session).get_all()


@routers.get('/<uuid:uuid>/', response_model=TapSchema)
async def detail(uuid: UUID, session: DBSessionDep):
    return TapService(session).get_by_uid(uuid)


@routers.post('/add', response_model=TapSchema)
async def add(connector: TapSchema, session: DBSessionDep):
    return await TapService(session).add_one(connector.model_dump())


@routers.delete('/delete/<uuid:uuid>/')
async def delete(uuid: UUID, session: DBSessionDep):
    await TapService(session).delete_by_uid(uuid)
    return 'ok'


@routers.patch('/update/<uuid:uuid>/', response_model=TapSchema)
async def patch(connector: TapSchema, uuid: UUID, session: DBSessionDep):
    return await TapService(session).update_one(uuid, connector.model_dump())
