"""Write the Black Opium-inspired kitchen perfume recipe to /output/entry.txt."""

import os

ENTRY = """Black Opium-inspired perfume (not the original) — 30g, ~18% strength.
Use a 0.1g scale and clean 50ml glass bottle. Weigh in order:
Base: vanilla fragrance oil 1.5g, patchouli essential oil 0.5g, cedarwood essential oil 0.4g.
Heart: coffee fragrance oil 1.2g, jasmine essential oil 0.6g, orange blossom (neroli) essential oil 0.5g.
Top: pear fragrance oil 0.6g, pink pepper essential oil 0.2g.
Use only skin-safe oils; obey each supplier's max rate. Add perfumer's alcohol (or 190-proof vodka) 24.5g, cap, shake 30 seconds.
Macerate 14 days in a dark cupboard, shaking daily. Rest 48 hours more, then decant into a labelled spray bottle with date. Coffee/vanilla lead; white florals soften, pear/pink pepper sparkle first, patchouli/cedar ground the dry-down.
Patch test: one spray inside elbow, wait 24 hours; stop if redness/itching. Keep from flame, eyes, broken skin; do not ingest. If too strong, add 5g alcohol, rest 3 days."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert ENTRY.strip(), "entry must not be whitespace-only"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
