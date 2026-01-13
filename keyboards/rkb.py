from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.utils.keyboard import ReplyKeyboardBuilder

from static.button_texts import ButtonTexts

class RKB:
    class User:
        @staticmethod
        def get_keyboard() -> ReplyKeyboardMarkup:
            return ReplyKeyboardMarkup(
                keyboard=[
                    [KeyboardButton(text="📱 Отправить мой контакт", request_contact=True)]
                ],
                resize_keyboard=True,
                one_time_keyboard=True
            )