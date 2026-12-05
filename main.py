#!/usr/bin/env python3
# Deterministic Wi-Fi roast entry writer
# Writes exactly one line to /output/entry.txt

ROAST = "My Wi-Fi router only works when I'm not in the room, which is literally its only useful feature."
ROAST_CHECK = len(ROAST.encode("utf-8").rstrip(b"\n"))

def main():
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ROAST + "\n")

if __name__ == "__main__":
    main()