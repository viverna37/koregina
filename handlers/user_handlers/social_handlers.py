from aiogram import F, Router
from aiogram.types import CallbackQuery

from keyboards.ikb import IKB

router = Router()

@router.callback_query(F.data == "social")
async def about_me(callback: CallbackQuery):
    await callback.message.edit_text("""Вот мои социальные сети, подписывайся😉""", reply_markup=IKB.User.get_social_keyboard())