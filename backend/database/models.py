from sqlalchemy import (
    Column,
    Integer,
    String,
    Numeric,
    DateTime,
    ForeignKey,
    Text
)

from sqlalchemy.orm import relationship

from datetime import datetime

from .connection import Base



# ==========================================================
# CUSTOMERS TABLE
# ==========================================================

class Customer(Base):

    __tablename__ = "customers"


    id = Column(
        Integer,
        primary_key=True
    )


    username = Column(
        String(50),
        unique=True,
        nullable=False
    )


    email = Column(
        String(100),
        unique=True,
        nullable=False
    )


    password_hash = Column(
        Text,
        nullable=False
    )


    phone = Column(
        String(20)
    )


    role = Column(
        String(20),
        default="customer"
    )


    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )


    # One customer can have many accounts

    accounts = relationship(
        "Account",
        back_populates="customer"
    )


    # One customer can have many login records

    login_history = relationship(
        "LoginHistory",
        back_populates="customer"
    )

    cards = relationship(
        "Card",
        back_populates="customer"
    )



# ==========================================================
# ACCOUNTS TABLE
# ==========================================================

class Account(Base):

    __tablename__ = "accounts"


    id = Column(
        Integer,
        primary_key=True
    )


    customer_id = Column(
        Integer,
        ForeignKey("customers.id"),
        nullable=False
    )


    account_number = Column(
        String(50),
        unique=True,
        nullable=False
    )


    account_type = Column(
        String(30)
    )


    balance = Column(
        Numeric(12,2),
        default=0
    )


    currency = Column(
        String(10),
        default="LKR"
    )


    status = Column(
        String(20),
        default="ACTIVE"
    )


    customer = relationship(
        "Customer",
        back_populates="accounts"
    )

    cards = relationship(
        "Card",
        back_populates="account"
    )


# ==========================================================
# TRANSACTIONS TABLE
# ==========================================================

class Transaction(Base):

    __tablename__ = "transactions"


    id = Column(
        Integer,
        primary_key=True
    )


    transaction_id = Column(
        String(100),
        unique=True,
        nullable=False
    )


    sender_account = Column(
        String(50)
    )


    receiver_account = Column(
        String(50)
    )


    receiver_bank = Column(
        String(100)
    )


    amount = Column(
        Numeric(12,2),
        nullable=False
    )


    currency = Column(
        String(10),
        default="LKR"
    )


    transaction_type = Column(
        String(30)
    )


    country = Column(
        String(50),
        default="SRI_LANKA"
    )


    transaction_count = Column(
        Integer,
        default=0
    )


    status = Column(
        String(30)
    )


    transaction_hash = Column(
        Text
    )

    digital_signature = Column(
        Text)


    transaction_time = Column(
        DateTime,
        default=datetime.utcnow
    )


    # Relationship with fraud alerts

    fraud_alerts = relationship(
        "FraudAlert",
        back_populates="transaction"
    )


    # Relationship with external transfers

    external_transfer = relationship(
        "ExternalTransfer",
        back_populates="transaction"
    )



# ==========================================================
# FRAUD ALERTS TABLE
# ==========================================================

class FraudAlert(Base):

    __tablename__ = "fraud_alerts"


    id = Column(
        Integer,
        primary_key=True
    )


    transaction_id = Column(
        Integer,
        ForeignKey("transactions.id"),
        nullable=False
    )


    risk_score = Column(
        Numeric(5,2)
    )


    risk_level = Column(
        String(20)
    )


    reason = Column(
        Text
    )


    action_taken = Column(
        Text
    )


    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )


    transaction = relationship(
        "Transaction",
        back_populates="fraud_alerts"
    )



# ==========================================================
# EXTERNAL TRANSFERS TABLE
# ==========================================================

class ExternalTransfer(Base):
    __tablename__ = "external_transfers"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    # Foreign key to transactions.id
    transaction_id = Column(
        Integer,
        ForeignKey("transactions.id"),
        nullable=False
    )

    bank_code = Column(
        String(50),
        nullable=False
    )

    receiver_account = Column(
        String(50),
        nullable=False
    )

    digital_signature = Column(
        Text,
        nullable=True
    )

    certificate = Column(
        Text,
        nullable=True
    )

    status = Column(
        String(30),
        nullable=False
    )

    transfer_time = Column(
        DateTime,
        default=datetime.utcnow
    )

    transaction = relationship(
        "Transaction",
        back_populates="external_transfer"
    )

# ==========================================================
# LOGIN HISTORY TABLE
# ==========================================================

class LoginHistory(Base):

    __tablename__ = "login_history"


    id = Column(
        Integer,
        primary_key=True
    )


    customer_id = Column(
        Integer,
        ForeignKey("customers.id")
    )


    ip_address = Column(
        String(50)
    )


    login_time = Column(
        DateTime,
        default=datetime.utcnow
    )


    status = Column(
        String(30)
    )


    customer = relationship(
        "Customer",
        back_populates="login_history"
    )



# ==========================================================
# AUDIT LOGS TABLE
# ==========================================================

class AuditLog(Base):

    __tablename__ = "audit_logs"


    id = Column(
        Integer,
        primary_key=True
    )


    action = Column(
        Text
    )


    username = Column(
        String(50)
    )


    log_time = Column(
        DateTime,
        default=datetime.utcnow
    )


# ==========================================================
# CARDS TABLE
# ==========================================================

class Card(Base):

    __tablename__ = "cards"


    id = Column(
        Integer,
        primary_key=True
    )


    customer_id = Column(
        Integer,
        ForeignKey("customers.id"),
        nullable=False
    )


    account_id = Column(
        Integer,
        ForeignKey("accounts.id"),
        nullable=False
    )


    card_number = Column(
        Text,
        nullable=False
    )


    expiry_date = Column(
        Text,
        nullable=False
    )


    pin_hash = Column(
        Text,
        nullable=False
    )


    card_type = Column(
        String(20),
        default="DEBIT"
    )


    status = Column(
        String(20),
        default="ACTIVE"
    )


    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )


    customer = relationship(
        "Customer",
        back_populates="cards"
    )


    account = relationship(
        "Account",
        back_populates="cards"
    )