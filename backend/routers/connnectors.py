from uuid import UUID

from fastapi import APIRouter, Request

connectors = APIRouter(prefix='/targets')


@connectors.get('/')
async def list(request: Request):
    pass


@connectors.get('/<uuid:uuid>/')
async def detail(uuid: UUID):
    pass


@connectors.post('/add')
async def add(request: Request):
    pass


@connectors.delete('/delete')
async def delete(request: Request):
    pass


@connectors.patch('/update')
async def patch(request: Request):
    pass
