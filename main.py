import time
import requests
import threading

def run_bot(name, urls, delay):
    while True:
        for url in urls:
            try:
                response = requests.get(url, timeout=10)
                print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] [{name}] {url} → {response.status_code}")
            except Exception as e:
                print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] [{name}] Error: {e}")
        time.sleep(delay)

# Bot1 - every 16s
bot1_urls = [
    "https://siyamahmmed.shop/zihadnr.php",
    "https://siyamahmmed.shop/jihadnr.php",
    "https://siyamahmmed.shop/isahaknr.php"
]

# Bot2 - every 10s
bot2_urls = [
    "https://siyamahmmed.shop/jihadr.php",
    "https://siyamahmmed.shop/hadiji.php",
    "https://siyamahmmed.shop/samiulrr.php",
    "https://siyamahmmed.shop/jimkar.php",
    "https://siyamahmmed.shop/zihadur.php"
]

# Bot3 - every 9s
bot3_urls = [f"https://zihadbd.shop/clientbot{i}.php" for i in range(1, 21)]

# Bot4 - every 16s
bot4_urls = [
    "https://zihadbd.shop/clientbot1.php",
    "https://zihadbd.shop/clientbot2.php",
    "https://zihadbd.shop/clientbot3.php",
    "https://zihadbd.shop/clientbot4.php",
    "https://zihadbd.shop/clientbot5.php",
    "https://zihadbd.shop/clientbot6.php"
]

# Run all bots in parallel
threading.Thread(target=run_bot, args=("16s bot1", bot1_urls, 16), daemon=True).start()
threading.Thread(target=run_bot, args=("10s bot2", bot2_urls, 10), daemon=True).start()
threading.Thread(target=run_bot, args=("9s bot3", bot3_urls, 9), daemon=True).start()
threading.Thread(target=run_bot, args=("16s bot4", bot4_urls, 16), daemon=True).start()

# Keep main thread alive
while True:
    time.sleep(60)