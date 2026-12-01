import os
import sqlite3
import pandas as pd

# Mengarahkan lokasi database otomatis ke folder yang sama dengan database.py
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_NAME = os.path.join(BASE_DIR, "preloved_data.db")
