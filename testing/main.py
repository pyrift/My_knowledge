from dotenv import load_dotenv
import os

load_dotenv()  # .env faylni yuklaydi

db_host = os.getenv('DB_HOST')
db_password = os.getenv('DB_PASSWORD')
port = os.getenv('PORT')

print(db_host)      # localhost
print(db_password)  # secret123
print(port)         # 3000