import aiosqlite
import asyncio
from typing import List, Dict, Any, Optional

class Database:
    def __init__(self, db_path: str = "shop.db"):
        self.db_path = db_path
        self.conn = None

    @property
    def connection(self) -> aiosqlite.Connection:
        if self.conn is None:
            raise RuntimeError("Database not connected. Call connect() first.")
        return self.conn

    async def connect(self):
        self.conn = await aiosqlite.connect(self.db_path)
        self.conn.row_factory = aiosqlite.Row
        await self.create_tables()

    async def create_tables(self):
        # Users table
        await self.connection.execute("""
            CREATE TABLE IF NOT EXISTS users (
                telegram_id INTEGER PRIMARY KEY,
                full_name TEXT,
                phone TEXT,
                language TEXT DEFAULT 'uz',
                is_admin BOOLEAN DEFAULT 0,
                joined_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # Categories table
        await self.connection.execute("""
            CREATE TABLE IF NOT EXISTS categories (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name_uz TEXT,
                name_ru TEXT,
                name_en TEXT
            )
        """)
        
        # Products table
        await self.connection.execute("""
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                category_id INTEGER,
                name_uz TEXT,
                name_ru TEXT,
                name_en TEXT,
                description_uz TEXT,
                description_ru TEXT,
                description_en TEXT,
                price REAL,
                image_id TEXT,
                is_visible BOOLEAN DEFAULT 1,
                FOREIGN KEY (category_id) REFERENCES categories (id)
            )
        """)
        
        # Cart table
        await self.connection.execute("""
            CREATE TABLE IF NOT EXISTS cart (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                product_id INTEGER,
                quantity INTEGER DEFAULT 1,
                FOREIGN KEY (user_id) REFERENCES users (telegram_id),
                FOREIGN KEY (product_id) REFERENCES products (id)
            )
        """)
        
        # Orders table
        await self.connection.execute("""
            CREATE TABLE IF NOT EXISTS orders (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                full_name TEXT,
                phone TEXT,
                address TEXT,
                delivery_type TEXT,
                payment_method TEXT,
                total_amount REAL,
                status TEXT DEFAULT 'pending',
                items_json TEXT,
                ordered_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users (telegram_id)
            )
        """)
        await self.connection.commit()

    # User Methods
    async def add_user(self, telegram_id, full_name, language='uz', is_admin=False):
        await self.connection.execute(
            "INSERT OR IGNORE INTO users (telegram_id, full_name, language, is_admin) VALUES (?, ?, ?, ?)",
            (telegram_id, full_name, language, is_admin)
        )
        await self.connection.commit()

    async def get_user(self, telegram_id):
        async with self.connection.execute("SELECT * FROM users WHERE telegram_id = ?", (telegram_id,)) as cursor:
            return await cursor.fetchone()

    async def update_user_lang(self, telegram_id, lang):
        await self.connection.execute("UPDATE users SET language = ? WHERE telegram_id = ?", (lang, telegram_id))
        await self.connection.commit()

    # Category Methods
    async def get_categories(self):
        async with self.connection.execute("SELECT * FROM categories") as cursor:
            return await cursor.fetchall()

    async def add_category(self, name_uz, name_ru, name_en):
        await self.connection.execute(
            "INSERT INTO categories (name_uz, name_ru, name_en) VALUES (?, ?, ?)",
            (name_uz, name_ru, name_en)
        )
        await self.connection.commit()

    # Product Methods
    async def get_products_by_category(self, category_id):
        async with self.connection.execute("SELECT * FROM products WHERE category_id = ? AND is_visible = 1", (category_id,)) as cursor:
            return await cursor.fetchall()

    async def add_product(self, category_id, name_uz, name_ru, name_en, desc_uz, desc_ru, desc_en, price, image_id):
        await self.connection.execute(
            """INSERT INTO products (category_id, name_uz, name_ru, name_en, description_uz, description_ru, description_en, price, image_id) 
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (category_id, name_uz, name_ru, name_en, desc_uz, desc_ru, desc_en, price, image_id)
        )
        await self.connection.commit()

    # Cart Methods
    async def add_to_cart(self, user_id, product_id, quantity=1):
        # Check if exists
        async with self.connection.execute("SELECT * FROM cart WHERE user_id = ? AND product_id = ?", (user_id, product_id)) as cursor:
            item = await cursor.fetchone()
            if item:
                await self.connection.execute("UPDATE cart SET quantity = quantity + ? WHERE id = ?", (quantity, item['id']))
            else:
                await self.connection.execute("INSERT INTO cart (user_id, product_id, quantity) VALUES (?, ?, ?)", (user_id, product_id, quantity))
        await self.connection.commit()

    async def get_cart(self, user_id):
        async with self.connection.execute("""
            SELECT cart.*, products.name_uz, products.name_ru, products.name_en, products.price 
            FROM cart 
            JOIN products ON cart.product_id = products.id 
            WHERE cart.user_id = ?
        """, (user_id,)) as cursor:
            return await cursor.fetchall()

    async def clear_cart(self, user_id):
        await self.connection.execute("DELETE FROM cart WHERE user_id = ?", (user_id,))
        await self.connection.commit()

    # Order Methods
    async def add_order(self, user_id, full_name, phone, address, delivery_type, payment_method, total_amount, items_json):
        await self.connection.execute(
            """INSERT INTO orders (user_id, full_name, phone, address, delivery_type, payment_method, total_amount, items_json) 
               VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
            (user_id, full_name, phone, address, delivery_type, payment_method, total_amount, items_json)
        )
        await self.connection.commit()

    async def get_total_users(self):
        async with self.connection.execute("SELECT COUNT(*) FROM users") as cursor:
            row = await cursor.fetchone()
            return row[0] if row else 0

    async def get_total_orders(self):
        async with self.connection.execute("SELECT COUNT(*) FROM orders") as cursor:
            row = await cursor.fetchone()
            return row[0] if row else 0

    async def get_total_revenue(self):
        async with self.connection.execute("SELECT SUM(total_amount) FROM orders") as cursor:
            row = await cursor.fetchone()
            return row[0] if row and row[0] else 0

    async def update_product_price(self, product_id, price):
        await self.connection.execute("UPDATE products SET price = ? WHERE id = ?", (price, product_id))
        await self.connection.commit()

    async def update_product_image(self, product_id, image_id):
        await self.connection.execute("UPDATE products SET image_id = ? WHERE id = ?", (image_id, product_id))
        await self.connection.commit()

    async def toggle_product_visibility(self, product_id):
        await self.connection.execute("UPDATE products SET is_visible = NOT is_visible WHERE id = ?", (product_id,))
        await self.connection.commit()

    async def get_product_by_id(self, product_id):
        async with self.connection.execute("SELECT * FROM products WHERE id = ?", (product_id,)) as cursor:
            return await cursor.fetchone()
