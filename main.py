"""Final entry: one deadpan real-life error message, beat by beat.

The line is: "ERR_FRIDGE_0x7D: Leftover tentatively identified as
soup; carbon dating results pending."

Why it works:
- The code comes first and reads like real firmware logging: a
  subsystem name (FRIDGE) plus a hex suffix (0x7D), the kind of
  opaque identifier a machine would emit without explaining itself.
  It promises a technical fault, which sets up the letdown.
- The "fault" is a painfully ordinary one: a leftover nobody can
  identify anymore. "Tentatively identified as soup" borrows the
  cautious language of a forensic report, as if the fridge ran a
  lab analysis and still is not sure -- that mismatch between the
  grave tone and the trivial subject is the first laugh.
- The semicolon keeps it in flat log-file register: no exclamation,
  no wink. The system is simply reporting status.
- The punchline lands last: "carbon dating results pending" quietly
  implies the leftover is old enough to need archaeology, and that
  somewhere a process is patiently awaiting those results. The
  problem (unidentifiable food), the code (cold machine log), and
  the payoff (geological age, bureaucratically pending) all point
  at the same joke instead of stacking unrelated gags.

Ten words total, comfortably inside the 25-word limit, so the whole
thing reads in one breath like a genuine error line.
"""

import os

LINE = "ERR_FRIDGE_0x7D: Leftover tentatively identified as soup; carbon dating results pending."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
