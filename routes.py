from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine
from resources import ResourceManager

models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_resource_manager():
    resources = ResourceManager()
    try:
        yield resources
    finally:
        # Cleanup resources if needed
        pass

@router.get('/test_table/')
async def get_test_table(db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager)):
    try:
        return await service.get_test_table(db, resources)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/test_table/')
async def post_test_table(raw_data: schemas.PostTestTable, db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager)):
    try:
        return await service.post_test_table(db, resources, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/test_table/u_id/')
async def get_test_table_u_id(u_id: int, db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager)):
    try:
        return await service.get_test_table_u_id(db, resources, u_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/test_table/u_id/')
async def put_test_table_u_id(raw_data: schemas.PutTestTableUId, db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager)):
    try:
        return await service.put_test_table_u_id(db, resources, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/test_table/u_id/')
async def delete_test_table_u_id(u_id: int, db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager)):
    try:
        return await service.delete_test_table_u_id(db, resources, u_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

