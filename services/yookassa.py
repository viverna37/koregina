import asyncio
from typing import Any

from aiogram import Bot
from sqlalchemy import select
from sqlalchemy.ext.asyncio.session import async_session

from database.db import DataBase
from yookassa import Configuration, Payment
import datetime

from config import load_config
from database.models import Payments

config = load_config()
Configuration.account_id = config.yookassa.account_id
Configuration.secret_key = config.yookassa.secret_key


async def create_payment(user_id: int, price: float, phone_number: str, db: DataBase, product: str) -> dict[str, Any]:
    payment = Payment.create({
        "amount": {
            "value": price,
            "currency": "RUB"
        },
        "confirmation": {
            "type": "redirect",
            "return_url": "https://t.me/yuliakoregina_bot"
        },
        "capture": True,
        "description": "Покупка платного материала",
        "receipt": {
            "customer": {
                "phone": phone_number
            },
            "items": [
                {
                    "description": "Покупка платного материала",
                    "quantity": "1.00",
                    "amount": {
                        "value": price,
                        "currency": "RUB"
                    },
                    "vat_code": 1,
                    "payment_mode": "full_payment",
                    "payment_subject": "commodity"
                }
            ]
        }
    })

    payment_id = payment.id
    payment_url = payment.confirmation.confirmation_url

    # Используем await вместо asyncio.run()
    await db.add_to_db(Payments(
        user_id=int(user_id),
        payment_id=payment_id,
        amount=price,
        product=product
    ))

    return {"payment_url": payment_url, "payment_id": payment_id}


async def check_payment_status(bot: Bot, db: DataBase):
    payments = await db.get_pending_payments()

    for pay in payments:
        try:
            status = Payment.find_one(pay.payment_id).status
            if status == "succeeded":
                await db.update_payment_status(pay.payment_id, "succeeded")

                # выдача продукта
                if pay.product == "hopper_video":
                    await bot.send_video(pay.user_id, video="BAACAgIAAxkBAAIBdGkjNA1yWkySimVr-BBdTTf73ZKMAAJIkAAC5uIhSZDtFKLmqi3-NgQ",
                                         caption="Ваш платёж подтверждён! Вот ваш видеоурок")

                if pay.product == "pay_1":
                    await bot.send_video(pay.user_id,
                                         video="BAACAgIAAxkBAAIB02knEsuEjUacC9LqerI5k2ZkSNlGAAIjggACgSZBSX98sXH7WbqwNgQ",
                                         caption="Ваш платёж подтверждён! Вот ваш видеоурок")

                    await bot.send_message(pay.user_id, "А так же дополнительные материалы\n\nhttps://teletype.in/@yuliakoregina/-2QwID2KlKj\n\nhttps://teletype.in/@yuliakoregina/uU31BbhS5gu")

                if pay.product == "pay_2":
                    await bot.send_video(pay.user_id,
                                         video="BAACAgIAAxkBAAID3mllCt5rxQkc9QLU83An75LdxMu1AAJvjQACUpcpS2TrpFswiiovOAQ",
                                         caption="Ваш платёж подтверждён! Вот ваш видеоурок")
                    await bot.send_message(pay.user_id,
                                           "А так же дополнительные материалы\n\nhttps://teletype.in/@yuliakoregina/z29oFjiujTj\n\nhttps://teletype.in/@yuliakoregina/jIrwUuNDn8V")

                if pay.product == "pay_3":
                    await bot.send_video(pay.user_id,
                                         video="BAACAgIAAxkBAAIB0WknEIU6ApJ6tKZJAWDxhYdOH_Z2AAKbkAAC4Ns5SRvSotaigcVaNgQ",
                                         caption="Ваш платёж подтверждён! Вот ваш видеоурок")
                    await bot.send_document(pay.user_id, "BQACAgIAAxkBAAIB0mknEPtKhDFbdowrjavpYRjYC8LyAAKhkAAC4Ns5SaPWwQvcJcAsNgQ")
                    await bot.send_message(pay.user_id, "А так же дополнительные материалы\n\nhttps://teletype.in/@yuliakoregina/UWliw7hmgdM\n\nhttps://teletype.in/@yuliakoregina/js5V4MzNbPx")

                if pay.product == "pay_4":
                    await bot.send_video(pay.user_id,
                                         video="BAACAgIAAxkBAAID3mllCt5rxQkc9QLU83An75LdxMu1AAJvjQACUpcpS2TrpFswiiovOAQ",
                                         caption="Ваш платёж подтверждён! Вот ваш видеоурок")
                    await bot.send_message(pay.user_id, "А так же дополнительные материалы\n\nhttps://teletype.in/@yuliakoregina/z29oFjiujTj\n\nhttps://teletype.in/@yuliakoregina/jIrwUuNDn8V")


                if pay.product == "pay_5":
                    await bot.send_video(pay.user_id,
                                         video="BAACAgIAAxkBAAID4mllDogURqV-Re-BoqBV50mO7qsgAAL0lQAC4NopS2cxGBuNpQepOAQ",
                                         caption="Ваш платёж подтверждён! Вот ваш видеоурок")
                    await bot.send_message(pay.user_id, "А так же дополнительные материалы\n\nhttps://teletype.in/@yuliakoregina/eV_HLAk1K7-\n\nhttps://teletype.in/@yuliakoregina/IynREAhgq-f")
                    await bot.send_document(pay.user_id, "BQACAgIAAxkBAAID32llDczQhkYoGBUU4cW3s4su0EJ3AALnlQAC4NopS66yK_ZuHg7MOAQ", )

            elif status in ("canceled", "expired"):
                await db.update_payment_status(pay.payment_id, "failed")

        except Exception as e:
            print(f"Ошибка при проверке платежа {pay.payment_id}: {e}")
