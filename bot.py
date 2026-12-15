
import os
import json
import time
import urllib.request
import urllib.parse

TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]

API = f"https://api.telegram.org/bot{TOKEN}/"

def call_api(method, data=None):
    payload = urllib.parse.urlencode(data or {}).encode()
    req = urllib.request.Request(API + method, data=payload)
    with urllib.request.urlopen(req, timeout=40) as response:
        return json.loads(response.read())

def send_message(chat_id, text):
    call_api("sendMessage", {
        "chat_id": chat_id,
        "text": text
    })

def main():
    offset = None
    print("GOLD SIGNAL AI PRO aktif")

    while True:
        try:
            params = {"timeout": 30}
            if offset is not None:
                params["offset"] = offset

            result = call_api("getUpdates", params)

            for update in result.get("result", []):
                offset = update["update_id"] + 1
                message = update.get("message", {})
                chat = message.get("chat", {})
                chat_id = str(chat.get("id", ""))
                command = message.get("text", "").split()[0].lower()

                if chat_id != CHAT_ID:
                    continue

                if command == "/start":
                    send_message(
                        chat_id,
                        "GOLD SIGNAL AI PRO aktif!\n"
                        "Ketik /signal untuk memeriksa status sinyal."
                    )

                elif command == "/signal":
                    send_message(
                        chat_id,
                        "XAUUSD\n"
                        "Sistem analisis belum terhubung.\n"
                        "Belum ada sinyal BUY/SELL yang terverifikasi."
                    )

        except Exception as error:
            print("Error:", error)
            time.sleep(5)

if __name__ == "__main__":
    main()
