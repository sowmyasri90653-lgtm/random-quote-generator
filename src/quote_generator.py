import random
from pathlib import Path

def load_quotes(path: str = "data/quotes.txt"):
    p = Path(path)
    if not p.exists():
        print(f"No quotes found at {path}")
        return []
    with p.open(encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]

def main():
    print("=== Random Quote Generator ===")
    quotes = load_quotes()
    if not quotes:
        return

    while True:
        quote = random.choice(quotes)
        print(f"\n{quote}")
        cmd = input("\nPress Enter for another quote or type 'quit' to exit: ").strip().lower()
        if cmd == "quit":
            print("Exiting...")
            break

if __name__ == "__main__":
    main()
