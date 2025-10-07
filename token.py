import requests
import time
#fdsfdsfsdfsdf

TOKEN = "7626617241:AAHhxyP-CESGTxyP1EdpMZcfIxAhyl7fu8E"
CHAT_ID = "349705105"
DECIMAL_PLACES = 2


def send_telegram_message(message):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    data = {"chat_id": CHAT_ID, "text": message}
    requests.post(url, data=data)


def get_xrp_price():
    url = "https://api.binance.com/api/v3/ticker/price?symbol=XRPUSDT"
    response = requests.get(url).json()
    return float(response["price"])


last_rounded = round(get_xrp_price(), DECIMAL_PLACES)

while True:
    try:
        current_price = round(get_xrp_price(), DECIMAL_PLACES)
        if current_price != last_rounded:
            send_telegram_message(f"XRP הגיע ל־{current_price}$")
            last_rounded = current_price
        time.sleep(5)
    except Exception as e:
        send_telegram_message(f"שגיאה: {e}")
        time.sleep(30)
