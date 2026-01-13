from aiogram import F, Router
from aiogram.types import CallbackQuery

from database.db import DataBase
from database.models import Referral
from keyboards.ikb import IKB

router = Router()

@router.callback_query(F.data == "friends")
async def about_me(callback: CallbackQuery, db: DataBase):
    reff_data = await db.get_from_db(Referral, filters={"referrer_id": callback.from_user.id})
    bot_data = await callback.bot.get_me()
    await callback.message.edit_text(f"👥 Приглашённые друзья: {len(reff_data)}\nВот твоя персональная ссылка для приглашения друзей\nhttps://t.me/{bot_data.username}?start=ref_{callback.from_user.id}", reply_markup=IKB.User.get_back_keyboard())