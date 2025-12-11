from fastapi import APIRouter, Depends, HTTPException, Query, Response, status
from redis.asyncio import Redis

from app.core.redis import get_redis
from app.schemas.phone_address import (
    PhoneAddressCreate,
    PhoneAddressOut,
    PhoneAddressUpdate,
)
from app.services.phone_address import (
    create_mapping,
    delete_mapping,
    get_address,
    update_address,
)

router = APIRouter()


@router.get("/{phone}", response_model=PhoneAddressOut)
async def read_phone_address(
    phone: str,
    redis: Redis = Depends(get_redis),
):
    address = await get_address(redis, phone)
    if address is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Phone not found")
    return PhoneAddressOut(phone=phone, address=address)


@router.post(
    "",
    response_model=PhoneAddressOut,
    status_code=status.HTTP_201_CREATED,
)
async def create_phone_address(
    payload: PhoneAddressCreate,
    response: Response,
    upsert: bool = Query(default=False),
    redis: Redis = Depends(get_redis),
):
    created, address = await create_mapping(redis, payload.phone, payload.address, upsert=upsert)

    if not created and not upsert:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Phone already exists")

    if upsert and not created:
        response.status_code = status.HTTP_200_OK

    return PhoneAddressOut(phone=payload.phone, address=address)


@router.put("/{phone}", response_model=PhoneAddressOut)
async def update_phone_address(
    phone: str,
    payload: PhoneAddressUpdate,
    redis: Redis = Depends(get_redis),
):
    updated = await update_address(redis, phone, payload.address)
    if not updated:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Phone not found")
    return PhoneAddressOut(phone=phone, address=payload.address)


@router.delete(
    "/{phone}",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_phone_address(
    phone: str,
    redis: Redis = Depends(get_redis),
):
    deleted = await delete_mapping(redis, phone)
    if not deleted:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Phone not found")
    return None
