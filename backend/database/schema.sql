-- -- ==================================================
-- -- CUSTOMERS
-- -- ==================================================

-- CREATE TABLE customers(

--     id INTEGER PRIMARY KEY AUTOINCREMENT,

--     username TEXT UNIQUE NOT NULL,

--     email TEXT UNIQUE NOT NULL,

--     password_hash TEXT NOT NULL,

--     phone TEXT,

--     role TEXT DEFAULT 'customer',

--     created_at DATETIME DEFAULT CURRENT_TIMESTAMP
-- );



-- -- ==================================================
-- -- ACCOUNTS
-- -- ==================================================

-- CREATE TABLE accounts(

--     id INTEGER PRIMARY KEY AUTOINCREMENT,

--     customer_id INTEGER NOT NULL,

--     account_number TEXT UNIQUE NOT NULL,

--     account_type TEXT,

--     balance FLOAT DEFAULT 0,

--     currency TEXT DEFAULT 'LKR',

--     status TEXT DEFAULT 'ACTIVE',

--     FOREIGN KEY(customer_id)
--     REFERENCES customers(id)

-- );



-- -- ==================================================
-- -- TRANSACTIONS
-- -- ==================================================

-- CREATE TABLE transactions(

--     id INTEGER PRIMARY KEY AUTOINCREMENT,

--     transaction_id TEXT UNIQUE NOT NULL,

--     sender_account TEXT,

--     receiver_account TEXT,

--     receiver_bank TEXT,

--     amount FLOAT NOT NULL,

--     currency TEXT DEFAULT 'LKR',

--     transaction_type TEXT CHECK(
--     transaction_type IN
--     (   
--          'DEPOSIT',
--          'WITHDRAWAL',
--           'TRANSFER',
--          'EXTERNAL_TRANSFER'
--       )
--     ),

--     country TEXT DEFAULT 'SRI_LANKA',

--     transaction_count INTEGER DEFAULT 0,

--     status TEXT,

--     transaction_hash TEXT,

--     timestamp DATETIME DEFAULT CURRENT_TIMESTAMP

-- );



-- -- ==================================================
-- -- FRAUD ALERTS
-- -- ==================================================

-- CREATE TABLE fraud_alerts(

--     id INTEGER PRIMARY KEY AUTOINCREMENT,

--     transaction_id INTEGER NOT NULL,

--     risk_score FLOAT,

--     risk_level TEXT,

--     reason TEXT,

--     action_taken TEXT,

--     created_at DATETIME DEFAULT CURRENT_TIMESTAMP,


--     FOREIGN KEY(transaction_id)
--     REFERENCES transactions(id)

-- );



-- -- ==================================================
-- -- EXTERNAL BANK TRANSFERS
-- -- ==================================================

-- CREATE TABLE external_transfers(

--     id INTEGER PRIMARY KEY AUTOINCREMENT,

--     transaction_id INTEGER NOT NULL,

--     bank_code TEXT NOT NULL,

--     receiver_account TEXT NOT NULL,

--     digital_signature TEXT,

--     certificate TEXT,

--     status TEXT,

--     timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,


--     FOREIGN KEY(transaction_id)
--     REFERENCES transactions(id)

-- );



-- -- ==================================================
-- -- LOGIN HISTORY
-- -- ==================================================

-- CREATE TABLE login_history(

--     id INTEGER PRIMARY KEY AUTOINCREMENT,

--     customer_id INTEGER,

--     ip_address TEXT,

--     login_time DATETIME DEFAULT CURRENT_TIMESTAMP,

--     status TEXT,


--     FOREIGN KEY(customer_id)
--     REFERENCES customers(id)

-- );



-- -- ==================================================
-- -- AUDIT LOGS
-- -- ==================================================

-- CREATE TABLE audit_logs(

--     id INTEGER PRIMARY KEY AUTOINCREMENT,

--     action TEXT,

--     username TEXT,

--     timestamp DATETIME DEFAULT CURRENT_TIMESTAMP

-- );

-- ==========================================
-- CARDS TABLE
-- ==========================================

CREATE TABLE IF NOT EXISTS cards
(
    id SERIAL PRIMARY KEY,

    account_id INTEGER NOT NULL,

    card_number TEXT NOT NULL,

    card_type VARCHAR(20)
    DEFAULT 'DEBIT',

    expiry_date VARCHAR(10)
    NOT NULL,

    pin_hash TEXT NOT NULL,

    status VARCHAR(20)
    DEFAULT 'ACTIVE',

    created_at TIMESTAMP
    DEFAULT CURRENT_TIMESTAMP,


    CONSTRAINT fk_cards_account
    FOREIGN KEY(account_id)
    REFERENCES accounts(id)
    ON DELETE CASCADE
);