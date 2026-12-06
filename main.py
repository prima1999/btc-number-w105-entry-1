import os

ENTRY_PARTS = (
    "Bitcoin will trade at $41,480 at 00:00 UTC on 8 December 2026 because ",
    "the slide back to $43,200 after 4-5 December closes of $45,500 and $45,028 ",
    "shows the bounce from the $42,000 low has failed, so a retest and ",
    "break of that low should extend to roughly 4% below spot.",
)

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    text = "".join(ENTRY_PARTS)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)

if __name__ == "__main__":
    main()
