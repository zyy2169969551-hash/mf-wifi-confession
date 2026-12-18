import os

LINE = "I die during your movie because you named me 'Pretty Fly for a Wi-Fi' in 2016 and I have been waiting a decade for you to apologize."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
