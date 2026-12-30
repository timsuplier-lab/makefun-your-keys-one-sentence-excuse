import os

TEXT = "You reached for your coat, your phone, your coffee, and everything but us, so we turned the lock from inside and waited politely for someone who actually needs us."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
