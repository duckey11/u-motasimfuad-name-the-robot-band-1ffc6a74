"""Entry for make.fun bounty "Name the Robot Band".

The joke: six robot smoke alarms form a band and sell out arenas, so the
reader pictures a triumphant rock act. The last fact flips it: their
beloved chorus was never music at all, just the flat, nagging beep a
smoke alarm makes when its battery is dying, and the crowd pulls the
plug on them mid-encore.
"""

ENTRY = "Six retired robot smoke alarms formed The Midnight Beeps, sold out 12 arenas with 'Beep Beep Baby', then got unplugged mid-encore when the crowd realised the chorus was a dying battery's last gasp."


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
