import threading
import requests
import uuid

BASE_URL = "http://127.0.0.1:8000"
USER_ID = f"phase2_{uuid.uuid4().hex[:8]}"

SUCCESS = 0
FAILED = 0

lock = threading.Lock()


def debit():
    global SUCCESS, FAILED

    response = requests.post(
        f"{BASE_URL}/wallets/{USER_ID}/debit",
        json={"amount": 10},
    )

    with lock:
        if response.status_code == 200:
            SUCCESS += 1
        else:
            FAILED += 1


def setup_wallet():
    requests.post(
        f"{BASE_URL}/wallets",
        json={"user_id": USER_ID},
    )

    requests.post(
        f"{BASE_URL}/wallets/{USER_ID}/credit",
        json={"amount": 100},
    )


def print_results():
    wallet = requests.get(
        f"{BASE_URL}/wallets/{USER_ID}"
    ).json()

    ledger = requests.get(
        f"{BASE_URL}/wallets/{USER_ID}/ledger"
    ).json()

    print("\n" + "=" * 50)
    print(f"Successful Debits : {SUCCESS}")
    print(f"Failed Debits     : {FAILED}")
    print(f"Final Balance     : {wallet['balance']}")
    print(f"Ledger Entries    : {len(ledger)}")
    print("=" * 50)


def main():
    setup_wallet()

    threads = []

    for _ in range(50):
        thread = threading.Thread(target=debit)
        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()

    print_results()


if __name__ == "__main__":
    main()