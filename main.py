"""Deliverable: write the home-entry line to /output/entry.txt."""

ENTRY_LINE = "Banana bread: mash overripe bananas into a sour cream batter, bake at 350°F until the toothpick pulls out with fudgy crumbs — it lasts exactly two grocery trips before I hide the last slice."


def main():
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE + "\n")
    print(ENTRY_LINE)


if __name__ == "__main__":
    main()