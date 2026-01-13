from aiogram import F, Router, types
from aiogram.types import Message, CallbackQuery, ReplyKeyboardRemove

from database.db import DataBase
from database.models import *
from keyboards.ikb import IKB

from static.message_texts import MessageTexts
from keyboards.rkb import RKB

router = Router()

# @router.message()
def message_to_html(message):
    if not message.text:
        return ""

    text = message.text
    entities = message.entities or []

    # Сортируем entities по offset в обратном порядке, чтобы не сбивать индексы
    entities_sorted = sorted(entities, key=lambda x: x.offset, reverse=True)

    # Преобразуем текст в список символов для удобства вставки тегов
    result = list(text)

    for entity in entities_sorted:
        start = entity.offset
        end = entity.offset + entity.length

        if entity.type == 'bold':
            tag_open = '<b>'
            tag_close = '</b>'
        elif entity.type == 'italic':
            tag_open = '<i>'
            tag_close = '</i>'
        elif entity.type == 'code':
            tag_open = '<code>'
            tag_close = '</code>'
        elif entity.type == 'pre':
            tag_open = '<pre>'
            tag_close = '</pre>'
        elif entity.type == 'text_link':
            tag_open = f'<a href="{entity.url}">'
            tag_close = '</a>'
        elif entity.type == 'underline':
            tag_open = '<u>'
            tag_close = '</u>'
        elif entity.type == 'strikethrough':
            tag_open = '<s>'
            tag_close = '</s>'
        else:
            continue

        # Вставляем закрывающий тег
        result[end:end] = list(tag_close)
        # Вставляем открывающий тег
        result[start:start] = list(tag_open)

    return ''.join(result)


# Использование

#
async def start_handler(message: Message):
    html_text = message_to_html(message)
    print(html_text)

@router.message(F.text == "/start")
async def start_handler(message: Message, db: DataBase):
    payload = message.text.split(maxsplit=1)[1] if len(message.text.split()) > 1 else None
    user = await db.get_from_db(model_class=User, filters={"user_id": message.from_user.id})
    if not user:
        await DataBase.add_to_db(User(
            user_id=message.from_user.id,
            username=message.from_user.username,
            fullname=message.from_user.full_name,
        ))
        # Добавим запись в реферальную таблицу, если параметр ref_*
        if payload and payload.startswith("ref_"):
            try:
                referrer_id = int(payload.split("_")[1])
                # Проверим, что реферер существует в БД
                referrer = await db.get_from_db(User, filters={"user_id": referrer_id})
                if referrer:
                    await db.add_to_db(Referral(
                        referrer_id=referrer[0].user_id,
                        referred_id=message.from_user.id,
                        timestamp=datetime.utcnow()
                    ))
                await message.bot.send_message(referrer_id,
                                               f"У вас новый рефферал @{message.from_user.username}\n",
                                               reply_markup=IKB.User.get_main_menu_keyboard())

            except (IndexError, ValueError):
                pass
        elif payload and payload.startswith("utm_"):
            utm_id = payload.split("_")[1]
            utm_data = await db.get_from_db(Utm, filters={"id": int(utm_id)})
            await db.update_db(Utm, filters={"id": int(utm_id)},
                               update_data={"statistics": int(utm_data[0].statistics) + 1})
        await message.answer(MessageTexts.start_message.format(message=message), reply_markup=RKB.User.get_keyboard())
        await message.answer("""Нажимайте на кнопку "Отправить контакт" и забирайте подарки, которые я для вас приготовила:
- Техника проведения созвонов с клиентами
- Пошаговый план, как сделать запуск в микроблоге

Это два коротких видео, которые точно увеличат вашу узнаваемость и доход

Отправляя контакт, вы соглашаетесь с <a href='https://disk.yandex.ru/i/ALy5a6NYn77A0Q'>политикой по обработке персональных данных</a>  и <a href='https://disk.yandex.ru/i/qjhx2aWl2hegyQ'>получение полезных материалов от меня</a>— без спама и перегруза. Только по делу и с заботой ❤️ И, конечно, вы всегда можете отказаться""",
            disable_web_page_preview=True
        )
        return
        # здесь отправка лид магнита
    await message.answer(MessageTexts.main_menu.format(message=message), reply_markup=IKB.User.get_main_menu_keyboard())


@router.message(F.contact)
async def process_contact(message: Message, db: DataBase):
    contact = message.contact

    # Проверяем, что контакт принадлежит отправителю
    if contact.user_id == message.from_user.id:
        await db.update_db(User, filters={"user_id": contact.user_id},
                           update_data={"phone_number": contact.phone_number})
        msg = await message.answer(
            ".",
            reply_markup=ReplyKeyboardRemove()
        )
        await msg.delete()
        await message.answer('''Давай перейдем на ты и поговорим про продажи 👍
Мы же за этим здесь все собрались: чтобы быть заметными, востребованными и при этом хорошо зарабатывать. Так?''',
                                            reply_markup=IKB.User.get_hopper_keyboard()
                                            )
    else:
        await message.answer(
            "⚠️ Это не ваш контакт! Пожалуйста, отправьте свой собственный контакт.",
            reply_markup=types.ReplyKeyboardRemove()
        )
