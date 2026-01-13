import asyncio

from aiogram import F, Router
from aiogram.types import CallbackQuery, InlineKeyboardButton, InlineKeyboardMarkup

from keyboards.ikb import IKB

router = Router()

SLIDES = {
    1: {
        "photo": "AgACAgIAAxkBAAOYaRtzQsFqO9_4Qe5XtxxOD_E8WkAAAhX4MRuYFVhKS0wPKtikbUABAAMCAAN5AAM2BA",
        "caption": """— Как создать продукт, который купят?
— Как заявить о себе так, чтобы услышали?
— Как продавать без навязчивости?
— Как выстроить личный бренд, чтобы клиенты шли сами?
— Как говорить о себе честно, но убедительно?

На эти вопросы я помогла найти ответы сотням экспертов.

<b>Я — Юлия Корегина, тренер по личному бренду, коммуникациям и мягким продажам.</b>

▪️Филолог по образованию — знаю силу слов
▪️Училась маркетингу — убедилась, что доверие решает всё
▪️Работала с топ-менеджерами международных компаний — вижу важность самоподачи
▪️15 лет в браке, двое детей — умею выстраивать долгосрочные отношения

<u>Объединяю этот опыт в работе с экспертами: помогаю быть заметными, уверенными и строить бренды, в которые влюбляются.</u>

Опираюсь на системный подход, честную обратную связь и поддержку без выгорания.

Работаю с клиентами по всему миру. Люблю живые встречи, путешествия и своё дело.
"""
    },
    2: {
        "photo": "AgACAgIAAxkBAAOZaRtzQkrLJIeh7ION5kmn0VxHpGUAAr30MRtKYLBLU9tE2Q8L1WoBAAMCAAN5AAM2BA",
        "caption": """Хотите на встречу-знакомство? Для продуктивного общения:
1. Напишите мне в ЛС: @YuliaKoregina
2. Ответьте на 3-4 вопроса о вашей актуальной задаче

<u>Встреча онлайн (30 минут), бесплатно.</u>

Варианты работы:
<b>🔹 Стратегическая сессия
🔹 Группа "Проявляйся и продавай"
🔹 Личный трекинг</b>

Оплата: карты мира, рассрочка для РФ.

Также провожу мероприятия по личному бренду, продажам и созданию продукта. Подписывайтесь на анонсы: @yuliakoregina_kanal

Можно: выступить спикером/спонсором, пригласить меня спикером.

Реквизиты:
Корегина Ю.К., ИНН 760304468006
Email: ip.koregina@yandex.ru

<i>По вопросам сотрудничества — в ЛС @YuliaKoregina</i>
"""
    }
}

def slider_kb(page: int):
    buttons = []

    if page > 1:
        buttons.append(InlineKeyboardButton(text="⬅ Назад", callback_data=f"slide_{page-1}"))

    if page < len(SLIDES):
        buttons.append(InlineKeyboardButton(text="➡ Далее", callback_data=f"slide_{page+1}"))

    buttons.append(InlineKeyboardButton(text="❌ Выйти", callback_data=f"back"))
    return InlineKeyboardMarkup(inline_keyboard=[buttons])




@router.callback_query(F.data.startswith("about_me"))
async def about_me_interest(callback: CallbackQuery):
    await callback.answer()
    # показываем первый слайд
    slide = SLIDES[1]

    await callback.message.answer_photo(
        photo=slide["photo"],
        caption=slide["caption"],
        reply_markup=slider_kb(1)
    )

from aiogram.types import InputMediaPhoto


@router.callback_query(F.data.startswith("slide_"))
async def slide_handler(callback: CallbackQuery):
    page = int(callback.data.split("_")[1])
    slide = SLIDES[page]

    await callback.message.edit_media(
        media=InputMediaPhoto(
            media=slide["photo"],
            caption=slide["caption"]
        ),
        reply_markup=slider_kb(page)
    )


