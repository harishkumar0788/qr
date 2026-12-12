import os
from dotenv import load_dotenv
from telethon.sync import TelegramClient
from telethon.sessions import StringSession

load_dotenv()

api_id_raw = os.getenv("API_ID", "").strip()
api_hash = os.getenv("API_HASH", "").strip()

if not api_id_raw:
    api_id_raw = input("Enter your API_ID: ").strip()
if not api_hash:
    api_hash = input("Enter your API_HASH: ").strip()

api_id = int(api_id_raw)
session_file = os.getenv("TG_SESSION", "session_name")

if os.path.exists(f"{session_file}.session"):
    print(f"Found existing {session_file}.session — extracting StringSession...")
    with TelegramClient(session_file, api_id, api_hash) as client:
        string_session = StringSession.save(client.session)
else:
    print("No local .session file found — logging in with phone number & OTP...")
    with TelegramClient(StringSession(), api_id, api_hash) as client:
        string_session = client.session.save()

print("\n================ COPY THIS SESSION_STRING ================\n")
print(string_session)
print("\n==========================================================\n")
