from aiogram.fsm.state import StatesGroup, State


class WithdrawalStates(StatesGroup):
    xbet_id = State()
    code = State()
    requisites = State()