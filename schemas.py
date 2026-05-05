from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ShopSettings(BaseModel):
    user_id: Optional[Union[int, float]]=None
    shop_name: Optional[str]=None
    is_accepting_orders: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadShopSettings(BaseModel):
    user_id: Optional[Union[int, float]]=None
    shop_name: Optional[str]=None
    is_accepting_orders: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Pies(BaseModel):
    name: Optional[str]=None
    image_url: Optional[str]=None
    sizes_json: Optional[str]=None
    is_available: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadPies(BaseModel):
    name: Optional[str]=None
    image_url: Optional[str]=None
    sizes_json: Optional[str]=None
    is_available: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Orders(BaseModel):
    customer_phone: Optional[str]=None
    delivery_address: Optional[str]=None
    items_json: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadOrders(BaseModel):
    customer_phone: Optional[str]=None
    delivery_address: Optional[str]=None
    items_json: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostShopSettings(BaseModel):
    user_id: Optional[Union[int, float]]=None
    shop_name: Optional[str]=None
    is_accepting_orders: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutShopSettingsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    shop_name: Optional[str]=None
    is_accepting_orders: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPies(BaseModel):
    name: Optional[str]=None
    image_url: Optional[str]=None
    sizes_json: Optional[str]=None
    is_available: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPiesId(BaseModel):
    id: Union[int, float] = Field(...)
    name: Optional[str]=None
    image_url: Optional[str]=None
    sizes_json: Optional[str]=None
    is_available: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostOrders(BaseModel):
    customer_phone: Optional[str]=None
    delivery_address: Optional[str]=None
    items_json: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutOrdersId(BaseModel):
    id: Union[int, float] = Field(...)
    customer_phone: Optional[str]=None
    delivery_address: Optional[str]=None
    items_json: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetShopSettingsIdQueryParams(BaseModel):
    """Query parameter validation for get_shop_settings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteShopSettingsIdQueryParams(BaseModel):
    """Query parameter validation for delete_shop_settings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPiesIdQueryParams(BaseModel):
    """Query parameter validation for get_pies_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePiesIdQueryParams(BaseModel):
    """Query parameter validation for delete_pies_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetOrdersIdQueryParams(BaseModel):
    """Query parameter validation for get_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteOrdersIdQueryParams(BaseModel):
    """Query parameter validation for delete_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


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
