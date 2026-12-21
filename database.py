
import sqlite3


class PasswordDatabase:

    def __init__(self, filename="vault.db"):
        self.connection = sqlite3.connect(filename)

        self.connection.execute("""
            CREATE TABLE IF NOT EXISTS accounts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                service TEXT NOT NULL,
                username TEXT NOT NULL,
                encrypted_password BLOB NOT NULL
            )
        """)

        self.connection.commit()

    def add_account(self, service, username, encrypted_password):
        self.connection.execute(
            """
            INSERT INTO accounts
            (service, username, encrypted_password)
            VALUES (?, ?, ?)
            """,
            (service, username, encrypted_password)
        )

        self.connection.commit()

    def get_accounts(self):
        cursor = self.connection.execute(
            "SELECT id, service, username, encrypted_password FROM accounts"
        )

        return cursor.fetchall()

    def delete_account(self, account_id):
        self.connection.execute(
            "DELETE FROM accounts WHERE id = ?",
            (account_id,)
        )

        self.connection.commit()

    def close(self):
        self.connection.close()
