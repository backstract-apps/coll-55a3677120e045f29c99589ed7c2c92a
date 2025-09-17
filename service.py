from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path
from resources import ResourceManager


async def get_test_table(db: Session, resources: ResourceManager):

    query = db.query(models.TestTable)

    test_table_all = query.all()
    test_table_all = (
        [new_data.to_dict() for new_data in test_table_all]
        if test_table_all
        else test_table_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"test_table_all": test_table_all},
    }
    return res


async def post_test_table(
    db: Session, resources: ResourceManager, raw_data: schemas.PostTestTable
):
    username: str = raw_data.username
    something: str = raw_data.something

    record_to_be_added = {"username": username, "something": something}
    new_test_table = models.TestTable(**record_to_be_added)
    db.add(new_test_table)
    db.commit()
    db.refresh(new_test_table)
    test_table_inserted_record = new_test_table.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"test_table_inserted_record": test_table_inserted_record},
    }
    return res


async def get_test_table_u_id(db: Session, resources: ResourceManager, u_id: int):

    query = db.query(models.TestTable)
    query = query.filter(and_(models.TestTable.u_id == u_id))

    test_table_one = query.first()

    test_table_one = (
        (
            test_table_one.to_dict()
            if hasattr(test_table_one, "to_dict")
            else vars(test_table_one)
        )
        if test_table_one
        else test_table_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"test_table_one": test_table_one},
    }
    return res


async def put_test_table_u_id(
    db: Session, resources: ResourceManager, raw_data: schemas.PutTestTableUId
):
    u_id: str = raw_data.u_id
    username: str = raw_data.username
    something: str = raw_data.something

    query = db.query(models.TestTable)
    query = query.filter(and_(models.TestTable.u_id == u_id))
    test_table_edited_record = query.first()

    if test_table_edited_record:
        for key, value in {
            "u_id": u_id,
            "username": username,
            "something": something,
        }.items():
            setattr(test_table_edited_record, key, value)

        db.commit()
        db.refresh(test_table_edited_record)

        test_table_edited_record = (
            test_table_edited_record.to_dict()
            if hasattr(test_table_edited_record, "to_dict")
            else vars(test_table_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"test_table_edited_record": test_table_edited_record},
    }
    return res


async def delete_test_table_u_id(db: Session, resources: ResourceManager, u_id: int):

    query = db.query(models.TestTable)
    query = query.filter(and_(models.TestTable.u_id == u_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        test_table_deleted = record_to_delete.to_dict()
    else:
        test_table_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"test_table_deleted": test_table_deleted},
    }
    return res
