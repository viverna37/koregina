from datetime import timedelta, datetime

from aiogram import Router, F, Bot
from aiogram.types import CallbackQuery, InputMediaPhoto
from aiogram.utils.keyboard import InlineKeyboardBuilder
import ast

from database.db import DataBase
from database.models import FunnelStep, User, FunnelUser
from keyboards.ikb import IKB
from services.yookassa import create_payment
from static.message_texts import MessageTexts

router = Router()

async def check_funnel_progress(bot: Bot, db: DataBase):
    users = await db.get_from_db(FunnelUser)
    for user in users:
        # завершивших воронку пропускаем
        max_step = 7  # 👉 можешь вынести в конфиг
        if user.current_step >= max_step:
            continue

        # прошло ли 24 часа?
        if datetime.utcnow() - user.last_step_time >= timedelta(days=1):

            next_step = user.current_step + 1
            step_data = await db.get_from_db(FunnelStep, filters={'step': next_step})

            if not step_data:
                continue

            # отправка следующего шага
            await send_step(bot, user.user_id, step_data[0], db)

            # обновление шага
            await db.update_db(FunnelUser, filters={"user_id": user.user_id}, update_data={'current_step': next_step, "last_step_time": datetime.utcnow()})


def next_step_kb(step: int):
    kb = InlineKeyboardBuilder()
    kb.button(text="Далее ➡️", callback_data=f"funnel_next_{step}")
    return kb.as_markup()


async def send_step(bot, user_id: int, step_data: FunnelStep, db: DataBase):
    if step_data.step != 7:
        markup = next_step_kb(step_data.step)
    else:
        user_data = (await db.get_from_db(User, filters={"user_id": user_id}))[0]
        payment_data = await create_payment(user_id, 990, user_data.phone_number, db, "hopper_video")

        markup = IKB.User.get_hopper_end_keyboard(payment_data['payment_url'], payment_data['payment_id'])
    if step_data.media_type == "text":
        await bot.send_message(
            chat_id=user_id,
            text=step_data.text,
            reply_markup=markup
        )


    elif step_data.media_type == "photo":
        # Извлекаем строку с массивом
        array_string = step_data.media_file_id[0]
        # Очищаем и парсим
        clean_string = array_string.strip("[]'\"\r\n ")
        file_ids = [fid.strip().strip("'\" ") for fid in clean_string.split(",") if fid.strip()]
        # Собираем медиагруппу
        media_group = [InputMediaPhoto(media=file_id) for file_id in file_ids]
        # Отправляем
        await bot.send_media_group(chat_id=user_id, media=media_group)
        # Текст и клавиатура отдельно
        if step_data.text or markup:
            await bot.send_message(
                chat_id=user_id,
                text=step_data.text or "📷",
                reply_markup=markup,
                parse_mode="HTML" if step_data.text else None
            )

@router.callback_query(F.data == "hopper")
async def hopper_callback(callback_data: CallbackQuery, db: DataBase):
    user_id = callback_data.from_user.id

    step = 1

    step_data = (await db.get_from_db(FunnelStep, filters={'step': step}))[0]
    user_step = await db.get_from_db(FunnelUser, filters={'user_id': user_id})
    if user_step:
        await db.update_db(FunnelUser, filters={'user_id': user_id}, update_data={'step': step})
    else:
        await db.add_to_db(FunnelUser(user_id=user_id, current_step=step))

    await send_step(callback_data.message.bot, user_id, step_data, db)


@router.callback_query(F.data.startswith("funnel_next_"))
async def funnel_next(callback: CallbackQuery, db: DataBase):
    user_id = callback.from_user.id
    user_data = await db.get_from_db(FunnelUser, filters={'user_id': user_id})
    current_step = user_data[0].current_step

    next_step = current_step + 1
    step_data = await db.get_from_db(FunnelStep, filters={'step': next_step})
    try:
        step_data = step_data[0]
    except IndexError:
        await callback.message.answer(MessageTexts.main_menu, reply_markup=IKB.User.get_main_menu_keyboard())
        await db.update_db(FunnelUser, filters={"user_id": user_id}, update_data={'current_step': 0})
        return

    # если шагов больше нет — можно закончить
    if not step_data:
        await callback.message.answer(MessageTexts.main_menu, reply_markup=IKB.User.get_main_menu_keyboard())
        await db.update_db(FunnelUser, filters={"user_id": user_id}, update_data={'current_step': 0})
        return

    await db.update_db(FunnelUser, filters={"user_id": user_id}, update_data={'current_step': next_step})

    # отправляем следующий пост
    await send_step(
        bot=callback.bot,
        user_id=user_id,
        step_data=step_data,
        db=db
    )

    await callback.answer()
