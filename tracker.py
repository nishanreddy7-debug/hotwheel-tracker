from playwright.sync_api import sync_playwright
import requests
import time

# ==============================
# TELEGRAM DETAILS
# ==============================

BOT_TOKEN = "8686701075:AAFxF_b6CctMnA26fKs-YGgckb99_RnG-9A"
CHAT_ID = "6105468929"

# ==============================
# HOTWHEELS LINKS
# ==============================

PRODUCTS = [
    {
        "name": "Hotwheel Ferrari",
        "url": "https://blinkit.com/prn/hot-wheels-ferrari-die-cast-car/prid/774454?srsltid=AfmBOopI9VDjKfNa6iQZK3MR95C4bN_SWt0smqTZlQf1GdY4e3PjDPBt"
    }
]

# ==============================

already_sent = set()


def notify(message):

    requests.post(
        f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
        data={
            "chat_id": CHAT_ID,
            "text": message
        }
    )


with sync_playwright() as p:

    browser = p.chromium.launch(
        channel="chrome",
        headless=True,
        args=[
            "--no-sandbox",
            "--disable-dev-shm-usage"
        ]
    )

    # LOAD SAVED LOGIN SESSION
    context = browser.new_context(
        storage_state="blinkit.json"
    )

    page = context.new_page()

    while True:

        for product in PRODUCTS:

            try:

                print(f"Checking {product['name']}")

                page.goto(product["url"])

                time.sleep(5)

                add_button = page.locator(
                    "button:has-text('ADD')"
                )

                in_stock = add_button.count() > 0

                if in_stock:

                    if product["name"] not in already_sent:

                        msg = (
                            f"🚨 {product['name']} IS IN STOCK!"
                        )

                        print(msg)

                        notify(msg)

                        already_sent.add(product["name"])

                else:
                    print("Out of stock")

            except Exception as e:
                print(e)

        print("Waiting 10 seconds...\n")

        time.sleep(10)