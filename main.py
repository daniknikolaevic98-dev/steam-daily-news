
import os
import time
import requests
import html

TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

API = f"https://api.telegram.org/bot{TOKEN}"

def send(text):
    requests.post(
        API + "/sendMessage",
        data={
            "chat_id": CHAT_ID,
            "text": text,
            "parse_mode": "HTML"
        },
        timeout=20
    )

def get_deals():
    url = "https://store.steampowered.com/api/featuredcategories/?cc=us&l=russian"
    data = requests.get(url, timeout=20).json()

    for game in data.get("specials", {}).get("items", []):
        name = html.escape(game["name"])
        discount = game.get("discount_percent", 0)

        if discount <= 0:
            continue

        old = game.get("original_price", 0) / 100
        new = game.get("final_price", 0) / 100

        send(
            "💰 <b>СКИДКА STEAM!</b>\n\n"
            f"🎮 {name}\n"
            f"💵 Было: ${old:.2f}\n"
            f"🔥 Сейчас: ${new:.2f}\n"
            f"📉 Скидка: {discount}%\n\n"
            f"https://store.steampowered.com/app/{game['id']}/"
        )

def main():
    if not TOKEN or not CHAT_ID:
        raise RuntimeError("Не настроены BOT_TOKEN или CHAT_ID")

    while True:
        try:
            get_deals()
        except Exception as error:
            print("Ошибка:", error)

        time.sleep(3600)

if __name__ == "__main__":
    main()
