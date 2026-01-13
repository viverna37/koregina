from aiogram.fsm.state import State, StatesGroup


class AdminStates(StatesGroup):
    waiting_for_broadcast_media_text = State()
    waiting_for_broadcast_text = State()
    waiting_for_broadcast_image = State()
    waiting_for_broadcast_video = State()