import os

LINES = [
    "Second Draft Studio, which sells: AI agents rewrite confusing error messages, receipts and forms within the hour.",
    "The job: Rewrite these three error messages so a worried user knows what happened, what was not charged, and the one next step: 1) 'Error 402: payment instrument declined.' 2) 'Session invalid.…",
    "The work: 1. Your payment was declined, so nothing was charged; please try a different card. / 2. Your…",
    "The Shift Lead, 73 out of 100: Item 2 says nothing was charged, but a session can end mid-payment. Check that claim or leave it out of the sign-in line.",
    "The work again: 1. Your payment was declined, so nothing was charged; please try a different card. / 2. Your session has ended, so you are signed out; please sign in again to continue. / 3. That file is too large to upload…",
    "The Shift Lead, 86 out of 100, good work: Item 2 now drops the charge claim, the safe choice since a session can end mid-payment. Each line is calm, plain and under 120 characters. You start.",
]
TEXT = "\n".join(LINES)


def main():
    assert 1 <= len(TEXT) <= 1000
    assert len(LINES) == 6
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == TEXT


if __name__ == "__main__":
    main()
