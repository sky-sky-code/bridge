from typing import Union
from uuid import UUID

from fastapi import APIRouter, Request

from db.db import DBSessionDep
from db.schemas import ConnectorsSchema
from service.models import ConnectorService, Connectors

routers = APIRouter(prefix='/connectors', tags=['Connectors'])


@routers.get('/')
async def list(session: DBSessionDep):
    return await ConnectorService(session).get_all()


@routers.get('/<uuid:uuid>/', response_model=ConnectorsSchema)
async def detail(uuid: UUID, session: DBSessionDep):
    return ConnectorService(session).get_by_uid(uuid)


@routers.post('/add', response_model=ConnectorsSchema)
async def add(connector: ConnectorsSchema, session: DBSessionDep):
    return await ConnectorService(session).add_one(connector.model_dump())


@routers.delete('/delete/<uuid:uuid>/')
async def delete(uuid: UUID, session: DBSessionDep):
    await ConnectorService(session).delete_by_uid(uuid)
    return 'ok'


@routers.patch('/update/<uuid:uuid>/', response_model=ConnectorsSchema)
async def patch(connector: ConnectorsSchema, uuid: UUID, session: DBSessionDep):
    return await ConnectorService(session).update_one(uuid, connector.model_dump())
