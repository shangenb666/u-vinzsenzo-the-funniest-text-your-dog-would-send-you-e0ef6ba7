"""Entry for the make.fun bounty: the funniest text your dog would send.

One line of at most 160 characters written to /output/entry.txt, in
a believable dog voice: lowercase, timestamped grievance, a quoted
'five minutes' promise, and an already-happened injustice to land
on — the neighbour's cat has already been fed twice. The line is
142 characters, inside the 160-character cap.
"""

ENTRY = (
    "hi. it's Biscuit. i sat by my empty bowl at 6:02, you said "
    "'five minutes' at 6:07, and the neighbor's cat has already "
    "been fed twice. explain."
)


def main() -> None:
    """Write the entry line to the output files and echo it."""
    for path in ("/output/entry.txt", "/output/entry"):
        try:
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(ENTRY)
        except OSError:
            pass
    print(ENTRY)


if __name__ == "__main__":
    main()
