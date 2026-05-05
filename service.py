from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
from fastapi.responses import RedirectResponse
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import os
import random
import asyncio
from pathlib import Path
from dotenv import load_dotenv


load_dotenv()


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_shop_settings(request: Request, db: Session):

    query = db.query(models.ShopSettings)

    shop_settings_all = query.all()
    shop_settings_all = (
        [new_data.to_dict() for new_data in shop_settings_all]
        if shop_settings_all
        else shop_settings_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"shop_settings_all": shop_settings_all},
    }
    return res


async def get_shop_settings_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.ShopSettings)
    query = query.filter(and_(models.ShopSettings.id == id))

    shop_settings_one = query.first()

    shop_settings_one = (
        (
            shop_settings_one.to_dict()
            if hasattr(shop_settings_one, "to_dict")
            else vars(shop_settings_one)
        )
        if shop_settings_one
        else shop_settings_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"shop_settings_one": shop_settings_one},
    }
    return res


async def post_shop_settings(
    request: Request,
    db: Session,
    raw_data: schemas.PostShopSettings,
):
    user_id: Union[int, float] = raw_data.user_id
    shop_name: str = raw_data.shop_name
    is_accepting_orders: Union[int, float] = raw_data.is_accepting_orders
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "shop_name": shop_name,
        "created_at_dt": created_at_dt,
        "is_accepting_orders": is_accepting_orders,
    }
    new_shop_settings = models.ShopSettings(**record_to_be_added)
    db.add(new_shop_settings)
    db.commit()
    db.refresh(new_shop_settings)
    shop_settings_inserted_record = new_shop_settings.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"shop_settings_inserted_record": shop_settings_inserted_record},
    }
    return res


async def put_shop_settings_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutShopSettingsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    shop_name: str = raw_data.shop_name
    is_accepting_orders: Union[int, float] = raw_data.is_accepting_orders
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.ShopSettings)
    query = query.filter(and_(models.ShopSettings.id == id))
    shop_settings_edited_record = query.first()

    if shop_settings_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "shop_name": shop_name,
            "created_at_dt": created_at_dt,
            "is_accepting_orders": is_accepting_orders,
        }.items():
            setattr(shop_settings_edited_record, key, value)

        db.commit()

        db.refresh(shop_settings_edited_record)

        shop_settings_edited_record = (
            shop_settings_edited_record.to_dict()
            if hasattr(shop_settings_edited_record, "to_dict")
            else vars(shop_settings_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"shop_settings_edited_record": shop_settings_edited_record},
    }
    return res


async def delete_shop_settings_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.ShopSettings)
    query = query.filter(and_(models.ShopSettings.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        shop_settings_deleted = record_to_delete.to_dict()
    else:
        shop_settings_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"shop_settings_deleted": shop_settings_deleted},
    }
    return res


async def get_pies(request: Request, db: Session):

    query = db.query(models.Pies)

    pies_all = query.all()
    pies_all = [new_data.to_dict() for new_data in pies_all] if pies_all else pies_all

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"pies_all": pies_all},
    }
    return res


async def get_pies_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Pies)
    query = query.filter(and_(models.Pies.id == id))

    pies_one = query.first()

    pies_one = (
        (pies_one.to_dict() if hasattr(pies_one, "to_dict") else vars(pies_one))
        if pies_one
        else pies_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"pies_one": pies_one},
    }
    return res


async def post_pies(
    request: Request,
    db: Session,
    raw_data: schemas.PostPies,
):
    name: str = raw_data.name
    image_url: str = raw_data.image_url
    sizes_json: str = raw_data.sizes_json
    is_available: Union[int, float] = raw_data.is_available
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "image_url": image_url,
        "sizes_json": sizes_json,
        "is_available": is_available,
        "created_at_dt": created_at_dt,
    }
    new_pies = models.Pies(**record_to_be_added)
    db.add(new_pies)
    db.commit()
    db.refresh(new_pies)
    pies_inserted_record = new_pies.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"pies_inserted_record": pies_inserted_record},
    }
    return res


async def put_pies_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutPiesId,
):
    id: Union[int, float] = raw_data.id
    name: str = raw_data.name
    image_url: str = raw_data.image_url
    sizes_json: str = raw_data.sizes_json
    is_available: Union[int, float] = raw_data.is_available
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Pies)
    query = query.filter(and_(models.Pies.id == id))
    pies_edited_record = query.first()

    if pies_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "image_url": image_url,
            "sizes_json": sizes_json,
            "is_available": is_available,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(pies_edited_record, key, value)

        db.commit()

        db.refresh(pies_edited_record)

        pies_edited_record = (
            pies_edited_record.to_dict()
            if hasattr(pies_edited_record, "to_dict")
            else vars(pies_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"pies_edited_record": pies_edited_record},
    }
    return res


async def delete_pies_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Pies)
    query = query.filter(and_(models.Pies.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        pies_deleted = record_to_delete.to_dict()
    else:
        pies_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"pies_deleted": pies_deleted},
    }
    return res


async def get_orders(request: Request, db: Session):

    query = db.query(models.Orders)

    orders_all = query.all()
    orders_all = (
        [new_data.to_dict() for new_data in orders_all] if orders_all else orders_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_all": orders_all},
    }
    return res


async def get_orders_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Orders)
    query = query.filter(and_(models.Orders.id == id))

    orders_one = query.first()

    orders_one = (
        (orders_one.to_dict() if hasattr(orders_one, "to_dict") else vars(orders_one))
        if orders_one
        else orders_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_one": orders_one},
    }
    return res


async def post_orders(
    request: Request,
    db: Session,
    raw_data: schemas.PostOrders,
):
    customer_phone: str = raw_data.customer_phone
    delivery_address: str = raw_data.delivery_address
    items_json: str = raw_data.items_json
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "status": status,
        "items_json": items_json,
        "created_at_dt": created_at_dt,
        "customer_phone": customer_phone,
        "delivery_address": delivery_address,
    }
    new_orders = models.Orders(**record_to_be_added)
    db.add(new_orders)
    db.commit()
    db.refresh(new_orders)
    orders_inserted_record = new_orders.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_inserted_record": orders_inserted_record},
    }
    return res


async def put_orders_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutOrdersId,
):
    id: Union[int, float] = raw_data.id
    customer_phone: str = raw_data.customer_phone
    delivery_address: str = raw_data.delivery_address
    items_json: str = raw_data.items_json
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Orders)
    query = query.filter(and_(models.Orders.id == id))
    orders_edited_record = query.first()

    if orders_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "items_json": items_json,
            "created_at_dt": created_at_dt,
            "customer_phone": customer_phone,
            "delivery_address": delivery_address,
        }.items():
            setattr(orders_edited_record, key, value)

        db.commit()

        db.refresh(orders_edited_record)

        orders_edited_record = (
            orders_edited_record.to_dict()
            if hasattr(orders_edited_record, "to_dict")
            else vars(orders_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_edited_record": orders_edited_record},
    }
    return res


async def delete_orders_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Orders)
    query = query.filter(and_(models.Orders.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        orders_deleted = record_to_delete.to_dict()
    else:
        orders_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_deleted": orders_deleted},
    }
    return res


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_login_google(
    request: Request, db: Session
):

    # define client

    try:
        import httpx

        async def google_login():
            async with httpx.AsyncClient() as client:
                headers = {
                    "Authorization": "Bearer v4.public.eyJlbWFpbF9pZCI6ICJhbG9saW5heUBnbWFpbC5jb20iLCAidXNlcl9pZCI6ICIwZTQ1MDBkNGUxMWE0ODgxOTRjMjAyN2EzY2I5YmQ3OCIsICJvcmdfaWQiOiAiTkEiLCAic3RhdGUiOiAic2lnbnVwIiwgInJvbGVfbmFtZSI6ICJOQSIsICJyb2xlX2lkIjogIk5BIiwgInBsYW5faWQiOiAiMTE0IiwgImFjY291bnRfdmVyaWZpZWQiOiAiMSIsICJhY2NvdW50X3N0YXR1cyI6ICIwIiwgInVzZXJfbmFtZSI6ICJOQVlBIiwgInNpZ251cF9xdWVzdGlvbiI6IDAsICJ0b2tlbl9saW1pdCI6IG51bGwsICJ0b2tlbl90eXBlIjogImFjY2VzcyIsICJleHAiOiAxNzc4NTQ3MTk0LCAiZXhwaXJ5X3RpbWUiOiAxNzc4NTQ3MTk0ffmQ3eLBMuPLMPG0SVS4u1aB0S7P7XRtTReSuSZVVSI4JsKhbcEd9EhFYdWVGU6hJ7VpQO8pRoMhf1saPr_4Uwo",
                    "Content-Type": "application/json",
                }

                res = await client.get(
                    "https://cc1fbde45ead-in-south-01.mayson.dev/sigma/api/v1/sso/auth/google/login?collection_id=coll_57170b815e9a4d109eb72eaf4aec6628",
                    headers=headers,
                )

            res.raise_for_status()

            try:
                response_obj = dict(res.json())
                final_url = response_obj.get("value")
                return final_url
            except Exception as e:
                return f"https://mayson.dev/not-found?reason={str(e)}"

        return RedirectResponse(url=await google_login())
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_me(request: Request, db: Session):

    # get auth header

    try:
        auth_header = request.headers.get("authorization").replace("Bearer ", "")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    import jwt

    try:
        user_profile = jwt.decode(
            auth_header,
            """gUIwlpXnVfpXcJ--jDnrpyYbTkiiKdSJjnuSOonQaT8=""",
            algorithms=["HS256"],
        )
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired.")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token.")

    # profile_data = user_profile["data"]

    try:
        profile_data = user_profile["data"]
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"user_profile": profile_data},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_login(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserLogin,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    oneRecord = query.first()

    oneRecord = (
        (oneRecord.to_dict() if hasattr(oneRecord, "to_dict") else vars(oneRecord))
        if oneRecord
        else oneRecord
    )

    if oneRecord:
        from passlib.hash import md5_crypt

        password_hash_mayson = oneRecord["password"]
        password_valid = md5_crypt.verify(password, password_hash_mayson)
        if password_valid:
            validated_password = True
        else:
            validated_password = False
    else:
        validated_password = False

    login_status: str = "Login initiated"

    if validated_password:

        login_status = "Login success"

    else:

        raise HTTPException(status_code=401, detail="Bad credentials.")

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """gUIwlpXnVfpXcJ--jDnrpyYbTkiiKdSJjnuSOonQaT8="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    login_status = "Login successful"

    res = {
        "status": 200,
        "message": "Login successful",
        "data": {"jwt": generated_jwt, "login_status": login_status},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_callback(
    request: Request, db: Session
):

    user_identity: str = "i"

    user_password: str = "top_secret_area_51"

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(user_password)

    # get user email from request

    try:
        param_obj = dict(request.query_params)

        not_found_page = "https://mayson.dev/not-found"
        user_identity = param_obj.get(
            "user_email", "no-user-identity-received-from-backend"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))
    has_a_record = query.count() > 0

    if has_a_record:
        pass

    else:

        record_to_be_added = {"email": user_identity, "password": encrypt_pass}
        new_users = models.Users(**record_to_be_added)
        db.add(new_users)
        db.commit()
        db.refresh(new_users)
        post_user_record = new_users.to_dict()

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """gUIwlpXnVfpXcJ--jDnrpyYbTkiiKdSJjnuSOonQaT8="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    # define client

    try:
        request_token = generated_jwt or "no-generated-jwt"
        request_provider = param_obj.get("provider", "no-provider-from-backend")
        final_url = f'{param_obj.get("frontend-redirect", not_found_page)}?token={request_token}&provider={request_provider}'

        return RedirectResponse(url=final_url)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_register(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserRegister,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    existing_record = query.first()

    existing_record = (
        (
            existing_record.to_dict()
            if hasattr(existing_record, "to_dict")
            else vars(existing_record)
        )
        if existing_record
        else existing_record
    )

    if existing_record:

        raise HTTPException(status_code=400, detail="User already exists.")
    else:
        pass

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(password)

    record_to_be_added = {"email": email, "password": encrypt_pass}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    post_user_record = new_users.to_dict()

    res = {"status": 200, "message": "User registered successfully", "data": {}}
    return res
