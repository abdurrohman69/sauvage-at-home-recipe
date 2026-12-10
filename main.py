#!/usr/bin/env python3
"""Sauvage at Home: One DIY Recipe.

One inspired-by DIY recipe, at most 1000 characters, built from the
public notes profile (Calabrian bergamot; Sichuan pepper, lavender and
star anise; ambroxan and vanilla). Stdlib only, deterministic. Writes
the champion recipe to /output/entry.txt (override with ENTRY_OUTPUT
for local runs).
"""

import os
import sys

CAP_CHARS = 1000
DEST = "/output/entry.txt"

# Champion from a 15-candidate pool. Plain phrasings were banned first
# (notes list with no proportions, brochure prose, vodka plus essential
# oils with no dilution or safety, claiming the proprietary formula,
# undiluted wear with no patch test), while the modal winning family --
# complete measured recipe plus maceration plus safety -- stayed in as
# the archetype the champion had to beat. It won blind pairwise duels
# in both label orders, clear/clear: dissolved ambroxan and vanilla
# stocks a home blender can actually measure, the ambroxan share
# justified as the trail, a measured week-two correction, and the
# safety block kept whole instead of traded for specs.
CHAMPION = (
    "Inspired-by, not Dior's formula: juicy Calabrian bergamot cracks "
    "open, Sichuan pepper prickles through clean lavender and star "
    "anise, then salty ambroxan wrapped in smoky vanilla carries the "
    "trail. For 30ml at 20% EDP, measure 6.0ml concentrate: top "
    "Calabrian bergamot FCF 1.40ml; heart lavender 1.10ml, Sichuan "
    "pepper 0.30ml, star anise 0.15ml, nutmeg 0.15ml; base ambroxan "
    "20% in alcohol 2.00ml, vanilla absolute 10% in alcohol 0.90ml. "
    "Ambroxan stock is largest because it is the trail; vanilla only "
    "rounds it. Blend base, then heart, then bergamot; rest sealed "
    "48h. Add 24.0ml perfumer's alcohol (96%), macerate amber/dark 4 "
    "weeks, shaking daily week one, then weekly; chill, filter if "
    "cloudy, rest 48h. Too sharp at week two: add vanilla stock "
    "0.10ml, wait a week. Safety: ventilate, gloves; flammable, keep "
    "from flame/heat; never wear undiluted or exceed supplier/IFRA "
    "limits; patch-test inner elbow 24h, avoid eyes/broken skin; "
    "store cool, dark, upright, away from children."
)


def main() -> int:
    # Concentrate arithmetic must close: the measured parts sum to the
    # stated 6.0ml concentrate, and 6.0 of 30ml is the stated 20% EDP.
    parts_ml = [1.40, 1.10, 0.30, 0.15, 0.15, 2.00, 0.90]
    assert abs(sum(parts_ml) - 6.0) < 1e-9
    assert abs(6.0 / 30.0 - 0.20) < 1e-9
    if not 1 <= len(CHAMPION) <= CAP_CHARS:
        print(f"recipe over cap: {len(CHAMPION)} chars", file=sys.stderr)
        return 1
    dest = os.environ.get("ENTRY_OUTPUT", DEST)
    os.makedirs(os.path.dirname(dest) or ".", exist_ok=True)
    with open(dest, "w", encoding="utf-8") as fh:
        fh.write(CHAMPION + "\n")
    print(CHAMPION)
    print(f"{len(CHAMPION)} chars (cap {CAP_CHARS})", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
