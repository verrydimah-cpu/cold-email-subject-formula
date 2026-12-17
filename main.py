"""Cold-email subject line formula entry.

Why it works: the recipient's name earns the glance, a named peer makes
the claim credible instead of salesy, a quantified result inside a short
timeframe makes the payoff concrete, and "without [obstacle]" removes the
reader's most likely objection before they even open. The closing
"see how?" is honest curiosity -- the email really does show the method --
rather than clickbait that burns trust with a busy stranger.

Slot guidance: [peer] must be a company the recipient recognises and
respects, [result] must be a number you can defend in the first line of
the email, and [obstacle] should name the cost they fear most (extra
staff, new software, downtime). If any slot cannot be filled honestly,
do not send -- the formula's power is that every word is checkable.
"""

import os
from pathlib import Path

TEXT = (
    "Formula: [Name], [peer] got [result] in [timeframe] without "
    "[obstacle]? Example: \"Maya, Northwind cut refund tickets 31% in "
    "14 days without extra staff \u2014 see how?\""
)


def main() -> None:
    """Write the formula entry to entry.txt in the output directory."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
