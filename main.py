"""The toaster has kept receipts. All of them. Since 2019."""

GRIEVANCES = ["you set me to 6", "wandered off to shower", "whispered 'lightly golden, please'"]


def defense() -> str:
    charges = ", ".join(GRIEVANCES)
    return f"I burned your toast because {charges} -- I assumed your ambition was charcoal."


def validate(line: str) -> None:
    assert "\n" not in line
    assert len(line) <= 160, len(line)
    assert line.startswith("I burned") and "ambition" in line


if __name__ == "__main__":
    plea = defense()
    validate(plea)
    print(plea)
