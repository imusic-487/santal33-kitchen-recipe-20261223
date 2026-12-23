import os

ENTRY = """Santal 33-Inspired Kitchen Perfume (100 gram batch)
Creamy sandalwood leads, with powdery iris and dry leather.

Ingredients
Perfumer's alcohol (ethanol): 81.7g
sandalwood oil: 6.0g
iris accord: 3.2g
leather accord: 2.6g
cedar (cedarwood) oil: 2.0g
ambrox solution: 1.5g
violet accord: 1.1g
papyrus accord: 1.1g
cardamom oil: 0.8g
Total: 100.0g

Steps
1. Weigh the oils and accords into a clean glass beaker on a 0.1g scale.
2. Add the alcohol slowly, stirring until clear.
3. Funnel into a dark glass spray bottle, cap, and shake gently.
4. Macerate in a cool, dark cupboard. Curing time: 3-4 weeks. Shake daily in week one, then leave undisturbed.
5. Test on a paper strip; if cloudy, rest one more week.

Warning: Patch-test first. Dab a little on your inner elbow and wait 24 hours; do not use more widely if skin turns red, itchy, or burning. Keep away from eyes, flames, and children.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    candidates = []
    if out_dir:
        candidates.append(os.path.join(out_dir, "entry.txt"))
    candidates.append(os.path.join("output", "entry.txt"))
    for path in candidates:
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(ENTRY)
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt")


if __name__ == "__main__":
    main()
