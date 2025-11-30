import uuid

from fastapi import APIRouter

router = APIRouter(prefix='/flow')


@router.post('/tap/')
async def add_tap():
    pass


@router.post('<tap_uuid:uuid>/bind/<target_uuid>/')
async def tap_bind_target(tap_uuid: uuid.UUID, target_uuid: uuid.UUID):
    pass


@router.post('/target/')
async def add_target():
    pass
