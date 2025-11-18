import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from config import TELEGRAM_TOKEN, USE_MOCK

if USE_MOCK:
    from bitrix_mock import get_expired_leads
else:
    from bitrix import get_expired_leads

from handlers import (
    build_keyboard,
    process_callback,
    admin_help,
    admin_debug,
    admin_reload
)


async def main():
    bot = Bot(token=TELEGRAM_TOKEN)
    dp = Dispatcher()


    @dp.message(Command("start"))
    async def start(message: types.Message):
        await message.answer("Бот запущен. Используйте /help")

    @dp.message(Command("help"))
    async def help_cmd(message: types.Message):
        await admin_help(message)

    @dp.message(Command("debug"))
    async def debug(message: types.Message):
        await admin_debug(message)

    @dp.message(Command("reload"))
    async def reload_cmd(message: types.Message):
        await admin_reload(message)

    @dp.message(Command("leads"))
    async def send_leads(message: types.Message):
        leads = get_expired_leads()

        if not leads:
            await message.answer("Лидов нет.")
            return

        for lead in leads:
            phone = lead["PHONE"][0]["VALUE"] if lead.get("PHONE") else "нет телефона"

            text = (
                f"Lead ID: {lead['ID']}\n"
                f"Название: {lead['TITLE']}\n"
                f"Телефон: {phone}"
            )

            kb = build_keyboard(lead["ID"])
            await message.answer(text, reply_markup=kb)

    @dp.callback_query()
    async def callbacks(callback: types.CallbackQuery):
        await process_callback(callback)

    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()


if __name__ == "__main__":
    asyncio.run(main())
