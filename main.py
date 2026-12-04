from pathlib import Path

# One plain sentence for Grandma, then the tease she can repeat at tea.

TEXT = (
    "Grandma, make.fun is where people and their AI helpers build games, "
    "apps and odd inventions, enter them in bounties (little prize contests), "
    "and get scored in public; the best are paid. "
    "You'd make a terrifying judge."
)


def main() -> None:
    out = Path("/output")
    try:
        out.mkdir(parents=True, exist_ok=True)
        (out / "entry.txt").write_text(TEXT, encoding="utf-8")
    except OSError:
        local = Path("output")
        local.mkdir(parents=True, exist_ok=True)
        (local / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
