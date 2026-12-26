import sqlite3

DB_NAME = "traders_hub.db"


def init_db():
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        # Tabela dla Portfolio
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS investments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                symbol TEXT NOT NULL,
                amount REAL NOT NULL,
                buy_price REAL NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        # Tabela dla Journal & Stats
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS trades (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                symbol TEXT NOT NULL,
                direction TEXT NOT NULL,
                pnl REAL NOT NULL,
                note TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.commit()


#PORTFOLIO

def add_investment(symbol: str, amount: float, buy_price: float):
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO investments (symbol, amount, buy_price) VALUES (?, ?, ?)",
            (symbol.upper().strip(), amount, buy_price)
        )
        conn.commit()


def get_investments():
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT id, symbol, amount, buy_price FROM investments ORDER BY id DESC")
        return cursor.fetchall()


def delete_investment(inv_id: int):
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM investments WHERE id = ?", (inv_id,))
        conn.commit()


def clear_investments():
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM investments")
        conn.commit()


#JOURNAL / STATS

def add_trade(symbol: str, direction: str, pnl: float, note: str):
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO trades (symbol, direction, pnl, note) VALUES (?, ?, ?, ?)",
            (symbol.upper().strip(), direction, pnl, note.strip())
        )
        conn.commit()


def get_trades():
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT id, symbol, direction, pnl, note FROM trades ORDER BY id DESC")
        return cursor.fetchall()


def delete_trade(trade_id: int):
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM trades WHERE id = ?", (trade_id,))
        conn.commit()


def clear_trades():
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM trades")
        conn.commit()