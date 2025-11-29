from uuid import UUID

from fastapi import APIRouter, Request

targets = APIRouter(prefix='/connectors')


@targets.get('/')
async def list(request: Request):
    pass


@targets.get('/<uuid:uuid>/')
async def detail(uuid: UUID):
    pass


@targets.post('/add')
async def add(request: Request):
    pass


@targets.delete('/delete')
async def delete(request: Request):
    pass


@targets.patch('/update')
async def patch(request: Request):
    pass
