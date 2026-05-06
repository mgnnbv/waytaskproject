from fastapi import APIRouter, Depends, Body

from sqlalchemy.ext.asyncio import AsyncSession

from src.db.engine import get_session
from src.crud import tasks

router = APIRouter(prefix="/tasks")


@router.post("")
async def create_task(
    title: str = Body(...), 
    description: str = Body(...), 
    project_id: int = Body(None),
    session: AsyncSession = Depends(get_session)
):
    return await tasks.create_task(title=title, 
                                   description=description, 
                                   project_id=project_id,
                                   session=session)


@router.get("")
async def get_tasks(session: AsyncSession = Depends(get_session)):
   return await tasks.get_tasks(session=session)


@router.get("/{task_id}")
async def get_task(task_id: int, 
                   session: AsyncSession = Depends(get_session)):
   return await tasks.get_task(task_id=task_id, session=session)


@router.put("/{task_id}")
async def update_task(
    task_id: int, 
    title: str = Body(None), 
    description: str = Body(None), 
    session: AsyncSession = Depends(get_session)
):
    return await tasks.update_task(
        task_id=task_id, 
        title=title, 
        description=description, 
        session=session
    )
    
@router.delete('/{task_id}')
async def delete_task(
    task_id: int,
    session: AsyncSession = Depends(get_session)):
    return await tasks.delete_task(task_id=task_id, session=session)
    
