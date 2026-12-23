import os

ENTRY = """Kitchen Santal (inspired by Santal 33, not the original): 100g batch, ~16% perfume.
Weigh on a 0.1g scale into dark glass: perfumer's alcohol 84.0g; sandalwood oil 7.0g; cedarwood oil 2.0g; iris/orris accord 2.0g; leather accord 1.4g; violet accord 1.0g; papyrus accord 1.0g; ambrox (ambroxan) 1.0g; cardamom oil 0.6g. Total 100.0g. Use ready-to-use accords.
1) Half the alcohol in first; add ambroxan, stand bottle in warm (not hot) water, swirl till clear.
2) Add iris, leather, papyrus, then sandalwood, cedar; swirl. Violet next, cardamom last for sparkle. Top up with rest of alcohol, cap, shake 1 minute.
3) Macerate/cure 4 weeks, cool and dark: shake daily week 1, then weekly. Test on a paper strip at weeks 2 and 4; judge at week 4, when sandalwood is creamy over dry leather/papyrus.
Patch test first: dab inside elbow, wait 24 hours; do not wear if red, itchy or sore. Keep off broken skin/eyes. Flammable: keep from flames."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
