import os

ENTRY = "December 31, 2029: the world ends at 11:59 PM when the universe's free trial expires and nobody clicks renew."


def main():
    # One-line doomsday prediction: Dec 31, 2029, the universe's free trial expires.
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
