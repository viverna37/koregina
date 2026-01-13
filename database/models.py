from sqlalchemy import Column, Integer, String, DateTime, BigInteger, Text, Boolean, Float, Date, ARRAY
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

from sqlalchemy.orm import relationship

# Создаем базовый класс для декларативных моделей
Base = declarative_base()


class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True)
    user_id = Column(BigInteger, unique=True)
    username = Column(Text)
    fullname = Column(Text)
    phone_number = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)

class Referral(Base):
    __tablename__ = 'referrals'

    id = Column(Integer, primary_key=True)
    referrer_id = Column(BigInteger)  # user_id из таблицы User
    referred_id = Column(BigInteger)  # user_id приглашённого
    timestamp = Column(DateTime, default=datetime.utcnow)

class Utm(Base):
    __tablename__ = 'utms'
    id = Column(Integer, primary_key=True)
    statistics = Column(Integer, default=0)
    name = Column(Text)


class Payments(Base):
    __tablename__ = 'payments'
    id = Column(Integer, primary_key=True)

    user_id = Column(BigInteger)
    payment_id = Column(Text)
    amount = Column(Integer)
    product = Column(Text)
    status = Column(Text, default="pending")

    created_at = Column(DateTime, default=datetime.utcnow)

class FunnelStep(Base):
    __tablename__ = 'funnel_steps'

    id = Column(Integer, primary_key=True)
    step = Column(Integer)
    text = Column(Text)
    media_type = Column(Text)
    media_file_id = Column(ARRAY(Text))


class FunnelUser(Base):
    __tablename__ = 'funnel_users'

    id = Column(Integer, primary_key=True)
    user_id = Column(BigInteger)
    current_step = Column(Integer)
    last_step_time = Column(DateTime, default=datetime.utcnow)