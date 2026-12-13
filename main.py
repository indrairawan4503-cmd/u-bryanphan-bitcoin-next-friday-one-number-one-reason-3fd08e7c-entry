import os

LINE = "$51,400: after November's record $6.2B outflow, spot ETFs took in $768.5M in four days."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
