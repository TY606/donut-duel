"""Donut duel recipe: print it, then save it."""
import os

ENTRY = (
    "Brown butter, miso caramel and toasted sesame on a pillowy "
    "yeast donut: sweet, salty, and gone in two bites."
)


def main():
    print(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/output.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
