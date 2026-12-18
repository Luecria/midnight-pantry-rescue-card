"""Midnight pantry rescue recipe card entry."""

import os


ENTRY = """MIDNIGHT MISO-BUTTER TUNA NOODLES
INGREDIENTS: 90 g spaghetti; 80 g frozen peas; 90 g drained oil-packed tuna; 20 g white miso; 20 g butter; 10 g chili crisp; 15 ml lemon juice + 2 g zest; 5 g salt; 1.2 L water
METHOD: Boil spaghetti in water + salt 7 min. At minute 5, add peas. Reserve 120 ml pasta water; drain. In the same pot over low heat, whisk miso, butter, chili crisp, and 80 ml pasta water until smooth. Fold in tuna, noodles, and peas; toss 1 min. Off heat, stir in lemon juice and zest. Taste.
TEXTURE CUE: Sauce should cling and look satin, not soupy; loosen with 10 ml pasta water if tight, or simmer 30 sec if loose.
PRO TIP: Miso burns easily. Whisk it with pasta water off heat first, then return to low only to emulsify."""

assert len(ENTRY) <= 950


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
