from aiogram.fsm.state import StatesGroup, State


class DepositStates(StatesGroup):
    xbet_id = State()
    amount = State()
    screenshot = State()