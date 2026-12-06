# Call the Bitcoin Number (make.fun)
# Gate: /output/entry.txt is UTF-8 text of at most 280 characters.
# The call is the program's whole text; main.py writes it.

import os

ENTRY = '$44,250 - liquidations halved from $2B to $1B in three days and funding sits neutral with Fear & Greed at 8: the forced sellers are thinning, not gone, so Bitcoin grinds back over $44,000 into Monday - but the Fed meets Tuesday, and nobody chases far ahead of it.'


def write_entry(text, out_dir="/output"):
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


def main():
    write_entry(ENTRY)
    print(f"wrote entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
