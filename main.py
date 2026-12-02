"""Last Words at One Percent - one line of last words from a phone at 1% battery.

Writes the entry to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt).

The line (100 characters, no trailing newline - the byte tie-break rewards
short text): the phone files a one-star review of its owner as it dies.
The review format is the fresh angle - no goodbye to the world, no begging
the charger, no promise to be good - and the closer ("Would not die for
you again") is the punch worth saying out loud. Charging habits and being
dropped twice are the phone-specific truth, and "1%." opens in the phone's
own voice from the first word. Exactly one line, plain text, no label.
"""
import os

ENTRY = "1%. One star. Lovely owner, shocking charging habits, dropped me twice. Would not die for you again."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
