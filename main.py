"""Midnight pantry rescue recipe entry for make.fun."""

import os


ENTRY = """MIDNIGHT PANTRY RESCUE: MISO-BUTTER TUNA NOODLES
Serves 1 · 12 min · one pan · no shop trip
INGREDIENTS
- 100 g dried spaghetti (or 120 g ramen), 600 ml water + 4 g salt
- 145 g drained canned tuna; 100 g frozen peas
- 20 g white miso + 20 g butter (1:1)
- 15 g lemon juice (1/2 lemon) + 10 g chili crisp
METHOD
1. Bring 600 ml salted water to a boil; cook noodles 6 min. Add peas at min 5; reserve 120 ml water, drain.
2. Same pan, low heat: melt butter, whisk in miso, then 60 ml reserved water until smooth.
3. Fold in tuna, noodles, peas, lemon, chili crisp. Toss 1-2 min until glossy and spoon-coating; loosen with splash of water if tight.
PRO TIP: Keep miso off a hard boil—whisk it into the hot reserved noodle water first, then melt in butter off heat so it stays silky and never grainy."""

assert len(ENTRY) <= 950


def main():
    output = ENTRY + "\n"
    try:
        output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(output)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(output)

    print(ENTRY)


if __name__ == "__main__":
    main()
