from aiogram.fsm.state import StatesGroup, State


class P2PStates(StatesGroup):
    waiting_for_deposit_id = State()
    waiting_for_withdrawal_id = State()
    waiting_code_withdrawal_id = State()
    waiting_for_withdrawal_requisites = State()
    in_p2p_chat = State()