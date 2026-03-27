import uuid
from functools import wraps
from typing import TypeVar, Generic, Type, Callable, Any
from venv import logger

from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import insert, select, delete, update

from db.models import Base, TapProperties, TapTargetFlowAssociation, TargetProperties, TapFlow, TargetFlow
from db.schemas.flow import TapBindTargetFlowSchema
from service.meltano.meltano import MeltanoYAMLManager

M = TypeVar('M', bound=Base)


def decorator_handle_exc(func: Callable) -> Callable:
    @wraps(func)
    async def wrapper(self, *args, **kwargs) -> Any:
        try:
            return await func(self, *args, **kwargs)
        except HTTPException:
            raise
        except IntegrityError as exc:
            await self.session.rollback()
            logger.warning(f"Integrity error in {func.__name__}: {exc}")
            raise HTTPException(
                status_code=400,
                detail=f"Data integrity error: {exc.orig}"
            )
        except SQLAlchemyError as exc:
            await self.session.rollback()
            logger.error(f"Database error in {func.__name__}: {exc}")
            raise HTTPException(
                status_code=500,
                detail="Database operation failed"
            )
        except Exception as exc:
            await self.session.rollback()
            logger.error(f"Unexpected error in {func.__name__}: {exc}")
            raise HTTPException(
                status_code=500,
                detail="Internal server error"
            )

    return wrapper


class BaseRepository(Generic[M]):
    model = Type[M]

    def __init__(self, session: AsyncSession):
        self.session = session

    @decorator_handle_exc
    async def get_one(self, *args):
        stmt = select(self.model).where(*args)
        res = await self.session.execute(stmt)
        return res.scalar_one_or_none()

    @decorator_handle_exc
    async def get_by_uid(self, uid):
        return await self.get_one(self.model.uid == uid)

    @decorator_handle_exc
    async def get_all(self):
        stmt = select(self.model)
        res = await self.session.execute(stmt)
        return res.scalars().all()

    @decorator_handle_exc
    async def add_one(self, values):
        stmt = insert(self.model).values(**values).returning(self.model)
        res = await self.session.execute(stmt)
        return res.scalar_one()

    async def add_many(self):
        pass

    @decorator_handle_exc
    async def delete_one(self, *args):
        stmt = delete(self.model).where()
        await self.session.execute(stmt)

    @decorator_handle_exc
    async def delete_by_uid(self, uid):
        await self.delete_one(self.model.uid == uid)

    @decorator_handle_exc
    async def update_one(self, uid: uuid.UUID, values: dict):
        stmt = update(self.model).where(self.model.uid == uid).values(**values).returning(self.model)
        res = await self.session.execute(stmt)
        return res.scalar_one()


class TapPropertiesService(BaseRepository):
    model = TapProperties


class TargetPropertiesService(BaseRepository):
    model = TargetProperties


class TargetFlowService(BaseRepository):
    model = TargetFlow
    meltano_file = MeltanoYAMLManager()

    async def add_one(self, values):
        target_flow: TargetFlow = await super().add_one(values)
        await self.session.refresh(target_flow)

        self.meltano_file.add_loaders(target_flow.name, 'target-postgres',
                                      target_flow.target_properties.extra_properties)
        return target_flow


class TapFlowService(BaseRepository):
    model = TapFlow
    meltano_file = MeltanoYAMLManager()

    async def add_one(self, values):
        tap_flow: TapFlow = await super().add_one(values)
        await self.session.refresh(tap_flow)

        self.meltano_file.add_extractors(tap_flow.name, 'tap-postgres',
                                         tap_flow.tap_properties.extra_properties, tap_flow.select)
        return tap_flow

    async def bind_target_flow(self, tap_bind_target: TapBindTargetFlowSchema):
        stmt = insert(TapTargetFlowAssociation).values(**tap_bind_target)
        await self.session.execute(stmt)
        tap_flow = await self.get_by_uid(tap_bind_target['tap_flow_id'])
        target_flow = await TargetFlowService(self.session).get_by_uid(tap_bind_target['target_flow_id'])
        self.meltano_file.add_schedules_dag(tap_flow.name, target_flow.name, tap_bind_target['interval'])
        return tap_flow


    # async def unbind_target_flow(self, tap_flow_uid, target_flow_uid):
    #     tap_flow: TapFlow = await self.get_by_uid(tap_flow_uid)
    #     target_flow = await TargetFlowService(self.session).get_by_uid(target_flow_uid)
    #
    #     if target_flow in tap_flow.target_flows:
    #         tap_flow.target_flows.remove(target_flow)
    #         self.session.add(tap_flow)
    #         await self.session.commit()
    #     return tap_flow
