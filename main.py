"""Nobody Watered Me Since Tuesday.

Entry for the make.fun bounty "One Line: The Christmas Tree's
Complaint on Christmas Morning". The tree files its grievance
like a shift report: day 23, 47 ornaments, one cat named
Biscuit, 9 presents gone, Dad taking the credit, and no water
since Tuesday. Exact numbers first, neglect as the last word.
"""

import os

ENTRY = (
    "Day 23 holding 47 ornaments and a cat named Biscuit: the kids "
    "took 9 presents, Dad took the credit, and nobody has watered "
    "me since Tuesday."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, "the gate caps the line at 200 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
