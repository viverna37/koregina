from aiogram import Router, F
from aiogram.types import CallbackQuery

from keyboards.ikb import IKB
from static.message_texts import MessageTexts

router = Router()



@router.callback_query(F.data.startswith("back"))
async def about_me(callback: CallbackQuery):
    args = callback.data.split("_")
    if len(args) >= 2:
        await callback.message.answer(MessageTexts.main_menu.format(message=callback.message), reply_markup=IKB.User.get_main_menu_keyboard())
    try:
        await callback.message.edit_text(MessageTexts.main_menu.format(message=callback.message), reply_markup=IKB.User.get_main_menu_keyboard())
    except:
        try:
            await callback.message.delete()
        except:
            pass
        await callback.message.answer(MessageTexts.main_menu.format(message=callback.message), reply_markup=IKB.User.get_main_menu_keyboard())
