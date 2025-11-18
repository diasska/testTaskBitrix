import asyncio
from aiogram import Bot

async def test():
    bot = Bot("8231395322:AAH8paI9eO3lIQYDTsphkKEp7i1Q5movmxQ")
    me = await bot.get_me()
    print(me)

asyncio.run(test())