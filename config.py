from dataclasses import dataclass
from environs import Env

@dataclass
class TgBot:
    token: str
    admin_ids: list[int]

@dataclass
class YooKassa:
    account_id: int
    secret_key: str

@dataclass
class DbConfig:
    host: str
    password: str
    user: str
    database: str
    port: int

@dataclass
class Config:
    tg_bot: TgBot
    db: DbConfig
    yookassa: YooKassa

def load_config(path: str = None) -> Config:
    env = Env()
    env.read_env(path)

    return Config(
        tg_bot=TgBot(
            token=env.str("BOT_TOKEN"),
            admin_ids=list(map(int, env.list("ADMIN_IDS"))),
        ),
        db=DbConfig(
            host=env.str("HOST"),
            password=env.str("PASSWORD"),
            user=env.str("USER"),
            database=env.str("DATABASE"),
            port=env.int("PORT")
        ),
        yookassa=YooKassa(
            account_id=int(env.str("ACCOUNT_ID")),
            secret_key=env.str("SECRET_KEY")
        )
    )
