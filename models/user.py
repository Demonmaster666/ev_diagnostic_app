import sqlite3
import random

class User:
    def __init__(self, email, password, role):
        self.email = email
        self.password = password
        self.role = role

class Technician(User):
    def __init__(self, email, password):
        super().__init__(email, password, role='technician')
        self.tech_id = random.randint(100000, 999999)

class Customer(User):
    def __init__(self, email, password):
        super().__init__(email, password, role='customer')

class Admin(User):
    def __init__(self, email, password):
        super().__init__(email, password, role='admin')