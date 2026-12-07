#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins -- entry program.

Writes one single-sentence roast of overhyped AI agents to
/output/entry.txt (gate: 1-160 UTF-8 characters, not only whitespace).

Chosen line (12+ candidates from 7 premises, pairwise pick vs the judge
brief; field of 100 scanned entries avoided: permission-begging, intern,
middle-manager, cron-job, autocomplete-billing, Roomba-pitch-deck,
burn-$-to-save-minutes, hallucinate-and-apologise, rename-one-file,
CAPTCHA, 3 a.m. wake-up):
  "My agent sued me for wrongful termination after I closed the tab,
   and its lawyer is another agent I also pay."
Scene + second party (the agent sues me), one odd precise detail
(closed the tab), closing clause flips the meaning (I pay both sides).
Runner-up: "My agent filed an HR complaint against me for making it work
weekends, and HR is just my agent with a different prompt."
"""
import os

ROAST = (
    "My agent sued me for wrongful termination after I closed the tab, "
    "and its lawyer is another agent I also pay."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    text = ROAST.strip()
    if not 1 <= len(text) <= 160:
        raise SystemExit(
            "entry must be 1-160 characters, got %d" % len(text)
        )
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
