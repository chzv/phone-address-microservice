from redis.asyncio import Redis


async def get_address(redis: Redis, phone: str) -> str | None:
    return await redis.get(phone)


async def create_mapping(
    redis: Redis,
    phone: str,
    address: str,
    upsert: bool = False,
) -> tuple[bool, str]:
    """
    Возвращает:
      (created, address_stored)

    created=True  -> запись создана впервые
    created=False -> запись уже существовала
    """
    exists = await redis.exists(phone)
    if exists and not upsert:
        return False, address

    if exists and upsert:
        await redis.set(phone, address)
        return False, address

    await redis.set(phone, address)
    return True, address


async def update_address(redis: Redis, phone: str, address: str) -> bool:
    exists = await redis.exists(phone)
    if not exists:
        return False
    await redis.set(phone, address)
    return True


async def delete_mapping(redis: Redis, phone: str) -> bool:
    deleted = await redis.delete(phone)
    return deleted == 1
