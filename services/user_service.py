from database.db import get_connection

class UserService:
    def __init__(self):
        self.conn = get_connection()

    def register_user(self, name: str, role: str):
        cursor = self.conn.cursor()
        cursor.execute(
            "INSERT INTO users (name, role) VALUES (?, ?)",
            (name, role)
        )
        self.conn.commit()
        print(f"User '{name}' registered successfully!")

    def list_users(self):
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM users")
        return cursor.fetchall()

    def get_user(self, user_id: int):
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM users WHERE id=?", (user_id,))
        return cursor.fetchone()
