"""One Formula, Same Face: a reusable AI image recipe.

Writes the formula to $MAKEFUN_OUTPUT_DIR/entry.txt (or ./entry.txt).
The three locks (A face anchor, S style, L light) are pasted verbatim
into every generation; only the scene slots change.
"""

import os
from pathlib import Path

LINES = [
    "Paste A+S+L verbatim; vary only [SCENE][ACT][WEAR].",
    "A='Mara Voss 34,long-oval,cheekbones widest,narrow chin;L-eye 3mm lower,R-brow straighter;4mm crescent scar L-brow tail;mole 6mm below R-mouth;nose-tip veers L;thin upper/full lower lip;eyes#3B2113 skin#C68B59 hair#17120F centre-part blunt jaw-bob,silver streak L-temple'",
    "S='matte gouache,dry-brush,flat shadow,2px ink;ONLY teal#0F4C4C ochre#D9A441 brick#B44A32 cream#F2E6CF'",
    "L='key cam-L 45deg above eyes,4300K,fill1:4,shadow falls R,catchlight 10oclock'",
]
LINES += [
    "USE A+S+L+[SCENE],[ACT],[WEAR],med shot,3/4 face,eyes lens",
    "1 A+S+L rainy night tram stop,wet umbrella,brick trench",
    "2 A+S+L desert noon observatory,aiming telescope,ochre jacket",
    "3 A+S+L wedding floor,laughing mid-spin,teal dress",
    "NEG no younger/prettier,symmetry-fix,mirrored scar/mole,photo/3D,blue-orange grade",
    "CHECK scar L-brow+mole R-mouth? L-eye lower,streak L-only? sample skin/hair hex;<=4 hues;shadow R,catchlight10;overlay1@40%:eyes/nose/mole align. Fail:reseed,never edit A/S/L.",
]


def render() -> str:
    """Join the formula lines; deterministic, no trailing newline games."""
    return "\n".join(LINES)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    target = Path(out_dir) / "entry.txt" if out_dir else Path("entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(render(), encoding="utf-8")


if __name__ == "__main__":
    main()
