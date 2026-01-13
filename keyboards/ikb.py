from typing import Any

from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder


class IKB:
    class Admin:
        @staticmethod
        def get_admin_main_keyboard() -> InlineKeyboardMarkup:
            builder = InlineKeyboardBuilder()
            builder.button(text="📝 Рассылка", callback_data="admin_broadcast")
            builder.button(text="🖼 Рассылка с картинкой", callback_data="admin_broadcast_photo")
            builder.button(text="📹 Рассылка с видео", callback_data="admin_broadcast_video")
            builder.button(text="➕ Добавить метку", callback_data="add_utm"),
            builder.button(text="📊 Статистика по меткам", callback_data="statistics_utm"),
            builder.button(text="🫂 Пользователи", callback_data="count_people"),
            builder.adjust(3, 2, 1)
            return builder.as_markup()

        @staticmethod
        def admin_cancel():
            builder = InlineKeyboardBuilder()
            builder.row(InlineKeyboardButton(text="❌ Отмена", callback_data="admin_back"))
            builder.adjust(1)
            return builder.as_markup()

        @staticmethod
        def utm_delete_keyboard(data):
            builder = InlineKeyboardBuilder()
            for i in enumerate(data):
                builder.row(
                    InlineKeyboardButton(
                        text=f"{i[0]}", callback_data=f"utm_delete_{i[1].id}")
                )
            builder.adjust(6)
            builder.row(
                InlineKeyboardButton(
                    text="❌ Выйти", callback_data="admin_back"))
            return builder.as_markup()


    class User:
        @staticmethod
        def get_main_menu_keyboard() -> InlineKeyboardMarkup:
            builder = InlineKeyboardBuilder()
            builder.button(text="🧑‍💻 Обо мне", callback_data="about_me")
            builder.button(text="📚 Материалы", callback_data="materials")
            builder.button(text="⭐ Кейсы", callback_data="reviews")
            builder.button(text="🔗 Мои соц. сети", callback_data="social")
            builder.button(text="⚙️ Мои услуги", callback_data="services")
            builder.button(text="🫂 Поддержка", url="https://t.me/m/6nVms4W8MjFi")
            builder.adjust(1)

            return builder.as_markup()

        @staticmethod
        def get_services_keyboard() -> InlineKeyboardMarkup:
            builder = InlineKeyboardBuilder()
            builder.button(text="Диагностика | Бесплатно", callback_data="service_0")
            builder.button(text="Стратегическая сессия | 20.000₽", callback_data="service_1")
            builder.button(text="Подготовка к выступлениям | 20.000₽", callback_data="service_4")
            builder.button(text="Группа «Проявляйся и продавай» 80.000₽", callback_data="service_5")
            builder.button(text="Личка «Проявляйся и продавай» | 120.000₽", callback_data="service_2")
            builder.button(text="Корпоративные тренинги | 15.000₽", callback_data="service_3")
            builder.button(text="🔙 Назад", callback_data="back")

            builder.adjust(1)

            return builder.as_markup()

        @staticmethod
        def get_service_keyboard(service_id: str, page: int , total_pages: int) -> InlineKeyboardMarkup:
            builder = InlineKeyboardBuilder()

            prev_page = page - 1 if page > 0 else 0
            next_page = page + 1 if page < total_pages - 1 else total_pages - 1

            # пагинация
            builder.row(
                InlineKeyboardButton(text="⬅️", callback_data=f"page_{service_id}_{prev_page}"),
                InlineKeyboardButton(text=f"{page + 1}/{total_pages}", callback_data="noop"),
                InlineKeyboardButton(text="➡️", callback_data=f"page_{service_id}_{next_page}")
            )

            # назад
            builder.row(
                InlineKeyboardButton(text="🔙 Назад", callback_data="services_back")
            )

            return builder.as_markup()

        @staticmethod
        def get_really_interested_keyboard() -> InlineKeyboardMarkup:
            builder = InlineKeyboardBuilder()
            builder.button(text="ДАА ❤️", callback_data="really_interested_yes")
            builder.button(text="Нет 👎", callback_data="really_interested_no")
            builder.adjust(1)

            return builder.as_markup()

        @staticmethod
        def get_materials_keyboard() -> InlineKeyboardMarkup:
            builder = InlineKeyboardBuilder()
            builder.button(text="Техника проведения диагностики с клиентом 🎁", callback_data="material_free_1")
            builder.button(text="Как сделать запуск в микроблоге 🎁", callback_data="material_free_2")
            builder.button(text="Как написать вашу самопрезентацию", callback_data="material_pay_1")
            builder.button(text="Как продавать в 2026", callback_data="material_pay_2")
            builder.button(text="Как подготовиться к выступлению", callback_data="material_pay_3")
            builder.button(text="Маркетинг для эксперта", callback_data="material_pay_4")
            builder.button(text="Искренний директ", callback_data="material_pay_5")
            builder.button(text="🔙 Назад", callback_data="back")
            builder.adjust(1)

            return builder.as_markup()

        @staticmethod
        def get_review_keyboards() -> InlineKeyboardMarkup:
            builder = InlineKeyboardBuilder()
            builder.button(text="Алексей Елисеев", callback_data="review_1")
            builder.button(text="Анастасия Чикарева", callback_data="review_2")
            builder.button(text="Ольга Храмова", callback_data="review_3")
            builder.button(text="🔙 Назад", callback_data="back")
            builder.adjust(1)

            return builder.as_markup()

        @staticmethod
        def get_payment_link_keyboard(payment_link: str, amount) -> InlineKeyboardMarkup:
            builder = InlineKeyboardBuilder()
            builder.button(text=f"Оплатить | {amount} руб.", url=payment_link)
            builder.button(text="🔙 Назад", callback_data="back")

            builder.adjust(1)

            return builder.as_markup()

        @staticmethod
        def get_paginated_keyboard(material_id: str, page: int, payment_link: str, amount):
            builder = InlineKeyboardBuilder()

            # кнопки пагинации
            prev_page = max(page - 1, 0)
            next_page = min(page + 1, 9)

            builder.row(
                InlineKeyboardButton(text="⬅️", callback_data=f"page_{material_id}_{prev_page}"),
                InlineKeyboardButton(text=f"{page + 1}/10", callback_data="noop"),
                InlineKeyboardButton(text="➡️", callback_data=f"page_{material_id}_{next_page}"),
            )

            # кнопки оплаты (ОНИ НЕ МЕНЯЮТСЯ)
            builder.button(text=f"Оплатить | {amount} руб.", url=payment_link)
            builder.button(text="🔙 Назад", callback_data="back")

            builder.adjust(3, 1, 1, 1)

            return builder.as_markup()

        @staticmethod
        def get_back_keyboard() -> InlineKeyboardMarkup:
            builder = InlineKeyboardBuilder()
            builder.button(text="🔙 Назад", callback_data="back")
            builder.adjust(1)

            return builder.as_markup()

        @staticmethod
        def get_confirm_keyboard() -> InlineKeyboardMarkup:
            builder = InlineKeyboardBuilder()
            builder.button(text="✅ Принимаю", callback_data="confirm_lic")
            builder.adjust(1)

            return builder.as_markup()

        @staticmethod
        def get_hopper_keyboard() -> InlineKeyboardMarkup:
            builder = InlineKeyboardBuilder()
            builder.button(text="Совершенно точно ❗", callback_data="hopper")
            builder.button(text="Главное меню 🏠", callback_data="back")
            builder.adjust(1)

            return builder.as_markup()

        @staticmethod
        def get_hopper_end_keyboard(payment_link: str, payment_id: str) -> InlineKeyboardMarkup:
            builder = InlineKeyboardBuilder()
            builder.button(text="Главное меню 🏠", callback_data="back_no_delete")
            builder.button(text="Оплатить урок", url=payment_link)
            builder.adjust(1)

            return builder.as_markup()

        @staticmethod
        def get_social_keyboard() -> InlineKeyboardMarkup:
            builder = InlineKeyboardBuilder()
            builder.button(text="📢 Мой телеграм канал", url="https://t.me/yuliakoregina_kanal")
            builder.button(text="📸 Нельзя грамм",
                           url="https://www.instagram.com/yuliakoregina?igsh=MXR0a2g4OXFzcmQ2OQ==&utm_source=ig_contact_invite")
            builder.button(text="🌐 Вконтакте", url="https://vk.com/yuliakoregina")
            builder.button(text="🔙 Назад", callback_data="back")

            builder.adjust(1)

            return builder.as_markup()