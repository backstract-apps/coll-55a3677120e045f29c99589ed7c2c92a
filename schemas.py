from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class TestTable(BaseModel):


class ReadTestTable(BaseModel):
    class Config:
        from_attributes = True




class PostTestTable(BaseModel):
    username: Optional[str]=None
    something: Optional[str]=None

    class Config:
        from_attributes = True



class PutTestTableUId(BaseModel):
    u_id: Optional[str]=None
    username: Optional[str]=None
    something: Optional[str]=None

    class Config:
        from_attributes = True

