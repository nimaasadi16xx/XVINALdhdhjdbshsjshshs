import requests
import time

TOKEN = "DCJGJB0TWPVULUHGDYWLLEWTZCTWCXXNELYCXGGCBAGYYGNJJJLQEISWCBIYRKIG"

BASE_URL = f"https://botapi.rubika.ir/v3/{TOKEN}"

user_states = {}

def send_message(chat_id, text):
    url = f"{BASE_URL}/sendMessage"

    data = {
        "chat_id": chat_id,
        "text": text
    }

    requests.post(url, json=data, timeout=20)


def get_updates():
    url = f"{BASE_URL}/getUpdates"
    response = requests.get(url, timeout=20)
    return response.json()


def main():
    last_update_id = 0

    print("XVINAL V4 BOT STARTED")

    while True:
        try:
            result = get_updates()

            updates = result.get("data", {}).get("updates", [])

            for update in updates:
                update_id = update.get("update_id", 0)

                if update_id <= last_update_id:
                    continue

                last_update_id = update_id

                message = update.get("message", {})
                chat_id = message.get("chat_id")
                text = message.get("text", "").strip()

                if not chat_id:
                    continue

                if text == "/start":
                    user_states[chat_id] = True
                    send_message(
                        chat_id,
                        "🔐 لطفاً رمز ورود را وارد کنید:"
                    )

                elif user_states.get(chat_id):

                    if text == "ASADI":
                        user_states[chat_id] = False

                        send_message(
                            chat_id,
                            "XVINAL V4 RO ASADI SAKHTE"
                        )

                    else:
                        send_message(
                            chat_id,
                            "❌ رمز اشتباه است!\nدوباره تلاش کنید."
                        )

        except Exception as e:
            print("ERROR:", e)
            time.sleep(5)

        time.sleep(1)


if __name__ == "__main__":
    main()
