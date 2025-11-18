from aiogram import types
from aiogram.utils.keyboard import InlineKeyboardBuilder
from config import USE_MOCK, BITRIX_WEBHOOK, MANAGER_CHAT_ID

if USE_MOCK:
    from bitrix_mock import add_comment, create_task, reload_mock
else:
    from bitrix import add_comment, create_task


def build_keyboard(lead_id):
    kb = InlineKeyboardBuilder()
    kb.button(text="✅ Called", callback_data=f"call_{lead_id}")
    kb.button(text="💬 Wrote", callback_data=f"write_{lead_id}")
    kb.button(text="⏳ Postpone", callback_data=f"later_{lead_id}")
    kb.adjust(1)
    return kb.as_markup()


async def process_callback(callback: types.CallbackQuery):
    action, lead_id = callback.data.split("_")

    if action == "call":
        add_comment(lead_id, "Manager called")
        await callback.message.answer(f"Комментарий добавлен: звонок. Lead {lead_id}")

    elif action == "write":
        add_comment(lead_id, "Manager wrote")
        await callback.message.answer(f"Комментарий добавлен: написал. Lead {lead_id}")

    elif action == "later":
        create_task(lead_id)
        await callback.message.answer(f"Создана задача по лиду {lead_id}")

    await callback.answer()


async def admin_help(message: types.Message):
    text = (
        "/leads — список лидов\n"
        "/reload — перезагрузить mock данные\n"
        "/debug — показать текущую конфигурацию\n"
        "/help — список команд\n"
    )
    await message.answer(text)


async def admin_debug(message: types.Message):
    text = (
        f"USE_MOCK: {USE_MOCK}\n"
        f"Bitrix URL: {BITRIX_WEBHOOK}\n"
        f"Manager chat: {MANAGER_CHAT_ID}\n"
    )
    await message.answer(text)


async def admin_reload(message: types.Message):
    if USE_MOCK:
        new_data = reload_mock()
        await message.answer(f"Mock обновлён. New leads: {len(new_data)}")
    else:
        await message.answer("Reload доступен только в mock-режиме.")
