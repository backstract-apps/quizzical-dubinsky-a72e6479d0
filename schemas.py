from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Employee(BaseModel):
    name: Optional[str]=None


class ReadEmployee(BaseModel):
    name: Optional[str]=None
    class Config:
        from_attributes = True


class MaysonPlatformAuthOtp(BaseModel):
    email: str
    otp: str
    validity: Optional[str]=None
    created_at: datetime.time


class ReadMaysonPlatformAuthOtp(BaseModel):
    email: str
    otp: str
    validity: Optional[str]=None
    created_at: datetime.time
    class Config:
        from_attributes = True


class Rahul(BaseModel):
    email: str
    password: str
    name: str
    phone: str


class ReadRahul(BaseModel):
    email: str
    password: str
    name: str
    phone: str
    class Config:
        from_attributes = True


class Shivam1(BaseModel):
    email: str
    password: str
    name: str
    phone: str


class ReadShivam1(BaseModel):
    email: str
    password: str
    name: str
    phone: str
    class Config:
        from_attributes = True


class User1(BaseModel):
    email: str
    password: str
    phone: str


class ReadUser1(BaseModel):
    email: str
    password: str
    phone: str
    class Config:
        from_attributes = True


class Userfjghdf(BaseModel):
    first_name: str
    last_name: Optional[str]=None
    email: str
    password: str
    phone: str
    gender: Optional[str]=None
    date_of_birth: Optional[datetime.date]=None
    address: Optional[str]=None
    city: Optional[str]=None
    state: Optional[str]=None
    country: Optional[str]=None
    zip_code: Optional[str]=None
    is_active: Optional[bool]=None
    created_at: Optional[datetime.time]=None
    updated_at: Optional[datetime.time]=None


class ReadUserfjghdf(BaseModel):
    first_name: str
    last_name: Optional[str]=None
    email: str
    password: str
    phone: str
    gender: Optional[str]=None
    date_of_birth: Optional[datetime.date]=None
    address: Optional[str]=None
    city: Optional[str]=None
    state: Optional[str]=None
    country: Optional[str]=None
    zip_code: Optional[str]=None
    is_active: Optional[bool]=None
    created_at: Optional[datetime.time]=None
    updated_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    phone: str


class ReadUsers(BaseModel):
    email: str
    password: str
    phone: str
    class Config:
        from_attributes = True




class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    phone: str = Field(..., max_length=15)

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    phone: str = Field(..., max_length=15)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthOtpEmailLogin(BaseModel):
    phone: str = Field(..., max_length=100)
    email: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthOtpEmailVerify(BaseModel):
    email: str = Field(..., max_length=100)
    otp: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
