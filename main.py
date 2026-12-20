import os

# Excuse for forgetting a birthday, spoken straight to Dave: the card
# was bought Tuesday, already apologised for being late on Wednesday,
# and then mailed to the sender instead -- one irreversible act, and
# the sting lands on the final word.
ENTRY = (
    "Happy birthday, Dave. I bought your card Tuesday, wrote "
    "'sorry this is late' in it Wednesday, and mailed it to myself."
)

assert 1 <= len(ENTRY) <= 200, len(ENTRY)
assert len(ENTRY) == 118, "exact judged length"
assert "\n" not in ENTRY and ENTRY.strip() == ENTRY
assert ENTRY.startswith("Happy birthday, Dave."), "named victim, literal voice"
assert "Tuesday" in ENTRY and "Wednesday" in ENTRY, "causal day chain"
assert ENTRY.index("Tuesday") < ENTRY.index("Wednesday")
assert "'sorry this is late'" in ENTRY, "prepared card makes it worse"
assert ENTRY.endswith("mailed it to myself."), "sting stays last"
assert ENTRY.count("card") == 1, "one card, one mechanism"
assert ENTRY.count("Dave") == 1 and "myself" in ENTRY, "sender, not Dave, got it"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
