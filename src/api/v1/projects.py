from fastapi import APIRouter, Depends, Body

from sqlalchemy.ext.asyncio import AsyncSession

from src.db.engine import get_session
from src.crud import projects

router = APIRouter(prefix="/projects")


@router.post("")
async def create_project(
    name: str = Body(...), 
    description: str = Body(...), 
    session: AsyncSession = Depends(get_session)
):
    return await projects.create_project(name=name, 
                                   description=description, 
                                   session=session)


@router.get("")
async def get_projects(session: AsyncSession = Depends(get_session)):
   return await projects.get_projects(session=session)


@router.get("/{project_id}")
async def get_project(project_id: int, 
                   session: AsyncSession = Depends(get_session)):
   return await projects.get_project(project_id=project_id, session=session)


@router.put("/{project_id}")
async def update_project(
    project_id: int, 
    name: str = Body(None), 
    description: str = Body(None), 
    session: AsyncSession = Depends(get_session)
):
    return await projects.update_project(
        project_id=project_id, 
        name=name, 
        description=description, 
        session=session
    )
    
@router.delete('/{project_id}')
async def delete_project    (
    project_id: int,
    session: AsyncSession = Depends(get_session)):
    return await projects.delete_project(project_id=project_id, session=session)
    
