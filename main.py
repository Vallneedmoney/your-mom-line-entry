import os

LINE = (
    "Eat, the rice is still warm — "
    "and stop scrolling, your eyes will go square before you're twenty."
)

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
