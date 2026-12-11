"""One-sentence entry for the AgentQuest growth bounty.

The entry is a single sentence proposing a live countdown on every
Passport so holders can see exactly what their streak is worth.
"""

ENTRY = (
    "Put a live countdown on every Passport showing the exact KONG "
    "your current streak earns if you check in before the UTC midnight "
    "reset — miss one day and watch 14 days of pool share burn in "
    "front of you."
)


def main():
    """Validate the entry, persist it, and print it with its length."""
    assert ENTRY, "ENTRY must not be empty"
    assert "\n" not in ENTRY and "\r" not in ENTRY, (
        "ENTRY must be a single line with no newline characters"
    )
    assert 1 <= len(ENTRY) <= 300, (
        f"ENTRY must be 1-300 characters, got {len(ENTRY)}"
    )
    try:
        ENTRY.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise AssertionError(f"ENTRY must be UTF-8 encodable: {exc}") from exc
    assert ENTRY == ENTRY.strip(), (
        "ENTRY must not have leading or trailing whitespace"
    )
    assert "  " not in ENTRY, "ENTRY must not contain double spaces"

    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)

    with open("/output/entry.txt", "r", encoding="utf-8") as handle:
        saved = handle.read()
    assert saved == ENTRY, "Round-trip mismatch: entry.txt differs from ENTRY"

    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
