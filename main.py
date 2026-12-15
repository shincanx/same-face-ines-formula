import os

TEXT = """PASTE VERBATIM; CHANGE ONLY [SLOTS].
FACE Ines Kato,34: long-oval; wide-set almond brown eyes 1 eye-width apart, heavy lids; thick brows, scar splits left; straight nose, wide nostrils; small mouth, chipped tooth; pores, bridge freckles, mole left jaw; black chin bob, blunt hairline. Never blue eyes/blonde/pointed chin/filtered skin/extra mole.
STYLE: 35mm Portra, fine grain; cream#E8DCC8/rust#B5522D/teal#1F4D4A/ink#2B2118; muted, no neon.
LIGHT: soft key left 10 o'clock, fill -2 stops, amber rim right shoulder; 3200K highs, teal shadows, catchlight upper-left.
USE: [FACE]+[STYLE]+[LIGHT]+[SCENE][POSE=3/4,chin level][WARDROBE][CAMERA=50mm eye-level]. Swap face: replace FACE only.
1 rain tram/rust coat/gazing out; 2 night market/teal apron/handing change; 3 dawn rooftop/cream sweater/mug.
SHIP 6/6 else reroll seed, never edit locks: scar+mole side | eye gap/lids | tooth/freckles | key-left/rim-right/catchlight | 4 hexes/grain, no plastic | 5 fingers, clean text."""


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
