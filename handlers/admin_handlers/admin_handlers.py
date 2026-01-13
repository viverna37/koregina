from aiogram import F, Router, types
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery

from keyboards.ikb import IKB

router = Router()

@router.message(F.text == '/admin')
async def start(message: types.Message):
    await message.answer("Вы в админ панели", reply_markup=IKB.Admin.get_admin_main_keyboard())

@router.callback_query(F.data == "admin_back")
async def start_broadcast(callback: CallbackQuery, state: FSMContext, config):
    await state.clear()
    if callback.from_user.id in config.tg_bot.admin_ids:
        await callback.message.edit_text("👨‍💻 Админ-панель\nВыберите действие:",
                             reply_markup=IKB.Admin.get_admin_main_keyboard())