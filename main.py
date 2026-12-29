import os

ENTRY = "Mayo the outsides of two sourdough slices, fill with 50g grated cheddar and 30g Gruyère, start cold in a dry pan, cover on low 5 min, flip 3 min, rest upright 1 min."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
