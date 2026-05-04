from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from src.db.models import Task
from src.exceptions import TaskNotFoundError, TaskAlreadyExistsError, ProjectNotFoundError


async def create_task(
    title: str, 
    description: str, 
    project_id: int,
    session: AsyncSession
):
    exists_taks = await session.execute(select(Task).where(Task.title == title))
    
    if exists_taks.scalar_one_or_none():
        raise TaskAlreadyExistsError()
    
    new_task = Task(
        title=title,
        description=description,
        project_id=project_id,
    )
    session.add(new_task)
    await session.commit()
    await session.refresh(new_task)
    return new_task


async def get_tasks(session: AsyncSession):
    result = await session.execute(select(Task))
    tasks = result.scalars().all()
    return tasks


async def get_task(task_id: int, session: AsyncSession):
    task = await session.get(Task, task_id)
    if not task:
        raise TaskNotFoundError()
    return task


async def update_task(
        task_id: int, 
        title: str, 
        description: str, 
        session: AsyncSession
):
    task = await session.get(Task, task_id)
    if not task:
        raise TaskNotFoundError()

    if title is not None:
        task.title = title
    
    if description is not None:
        task.description = description

    return task


async def delete_task(
        task_id: int,
        session: AsyncSession,
):
    task = await session.get(Task, task_id)
    if not task:
        raise TaskNotFoundError()
    await session.delete(task)
    await session.commit()



# async def get_project(project_id: int, session: AsyncSession):
#     project = await session.get(Project, project_id)

#     if not project:
#         raise ProjectNotFoundError()
#     return project