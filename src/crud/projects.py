from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from src.db.models import Project
from src.exceptions import ProjectNotFoundError, ProjectAlreadyExistsError


async def create_project(
    name: str, 
    description: str, 
    session: AsyncSession
):
    exists_projects = await session.execute(select(Project).where(Project.name == name))
    
    if exists_projects.scalar_one_or_none():
        raise ProjectAlreadyExistsError()
    
    new_project = Project(
        name=name,
        description=description,
    )
    session.add(new_project)
    await session.commit()
    await session.refresh(new_project)
    return new_project


async def get_projects(session: AsyncSession):
    result = await session.execute(select(Project))
    Projects = result.scalars().all()
    return Projects


async def get_project(project_id: int, session: AsyncSession):
    project = await session.get(Project, project_id)
    if not project:
        raise ProjectNotFoundError()
    return project


async def update_project(
        project_id: int, 
        name: str, 
        description: str, 
        session: AsyncSession
):
    project = await session.get(Project, project_id)
    if not project:
        raise ProjectNotFoundError()

    if name is not None:
        project.name = name
    
    if description is not None:
        project.description = description

    return project


async def delete_project(
        project_id: int,
        session: AsyncSession,
):
    project = await session.get(Project, project_id)
    if not project:
        raise ProjectNotFoundError()
    await session.delete(project)
    await session.commit()



# async def get_project(project_id: int, session: AsyncSession):
#     project = await session.get(Project, project_id)

#     if not project:
#         raise ProjectNotFoundError()
#     return project