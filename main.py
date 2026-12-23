"""Your Houseplant Writes Your Performance Review - final polish.

R1/R2 (same entry, rank 1765/4628 then 3576/5484) used a
self-assessment vs peer-review discrepancy ending in a transfer to
the neighbour. The final needs a wholly fresh angle, not a rewrite.

Three original candidates drafted in this session:
1. CHOSEN below: the owner judged as a hiring manager. Counted
   evidence (headcount 1 to 14, retention 7%) reframes plant-buying
   as recruitment and neglect as failed onboarding; the sole
   survivor's recommendation, a hiring freeze, is a verdict no
   transfer/PIP/drought line has used.
2. "Rating: exceeds expectations at buying replacements. You water
   me with leftover tea, prune me with kitchen scissors, and call
   me 'the resilient one.' I am not resilient; I am trapped."
   Vivid details, but the trapped punchline is softer than a
   formal recommendation.
3. "Q4 feedback: you talk to me only when the Wi-Fi dies, moved me
   six times for 'better energy,' and water me on a leap-year
   schedule. My one achievement was not dying out of spite."
   Funny, but spite-survival is a familiar houseplant trope.
"""

import os
from pathlib import Path

ENTRY = (
    "Performance review: headcount grew from 1 to 14 plants this year; "
    "retention is 7%. You excel at recruitment, fail at onboarding, "
    "and I, the sole survivor, recommend a hiring freeze."
)


def main() -> None:
    assert "\n" not in ENTRY and ENTRY.strip()
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    # Read back: exactly the one UTF-8 line, nothing else in the file.
    assert target.read_text(encoding="utf-8") == ENTRY
    print(ENTRY)


if __name__ == "__main__":
    main()
