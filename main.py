#!/usr/bin/env python3
"""Print an original inspired-by citrus-rose-patchouli perfume recipe.

No arguments. Writes entry.txt into $MAKEFUN_OUTPUT_DIR (default ".")
and prints exactly the same text to stdout.
"""

import os
from pathlib import Path

# (phase, material, percent of concentrate, what it does)
FORMULA = [
    # --- Top: the sparkling citrus opening (26%) ---
    ("Top", "Bergamot oil, FCF (furanocoumarin-free)", 10.0, "bright, tea-like citrus sparkle"),
    ("Top", "Sweet orange oil", 6.0, "juicy, sunny sweetness"),
    ("Top", "Grapefruit oil", 4.0, "tart, modern freshness"),
    ("Top", "Dihydromyrcenol", 2.0, "clean, lime-like lift and diffusion"),
    ("Top", "Linalool", 4.0, "soft floral-citrus bridge into the heart"),
    # --- Heart: rose, jasmine and a litchi glint (36%) ---
    ("Heart", "Phenyl ethyl alcohol", 8.0, "dewy, honeyed rose body"),
    ("Heart", "Geraniol", 3.5, "fresh rose-petal facet"),
    ("Heart", "Citronellol", 3.0, "rosy, slightly lemony fullness"),
    ("Heart", "Rose absolute", 1.0, "real rose depth and richness"),
    ("Heart", "Hedione (methyl dihydrojasmonate)", 9.0, "transparent jasmine air and radiance"),
    ("Heart", "Benzyl acetate", 2.5, "jasmine-petal brightness"),
    ("Heart", "Jasmine sambac absolute", 0.7, "creamy white-floral warmth"),
    ("Heart", "Hydroxycitronellal", 2.0, "clean lily-muguet freshness"),
    ("Heart", "Ylang ylang oil, extra grade", 1.2, "exotic floral creaminess"),
    ("Heart", "Litchi accord (commercial fruity-floral base)", 3.0, "the signature juicy litchi glint"),
    ("Heart", "Rose oxide", 0.2, "green, metallic litchi-rose sparkle; very potent"),
    ("Heart", "Linalyl acetate", 1.8, "bergamot-lavender softness, rounds the citrus"),
    ("Heart", "Ethyl maltol", 0.1, "a whisper of fruity sweetness; do not exceed"),
    # --- Base: patchouli, vetiver, white musk (38%) ---
    ("Base", "Patchouli oil, light / fractionated", 8.5, "the earthy-chic signature; light grade avoids muddiness"),
    ("Base", "Vetiver oil (Haiti)", 1.5, "dry, green, elegant earthiness"),
    ("Base", "Iso E Super", 8.0, "velvety woody-amber diffusion and longevity"),
    ("Base", "Ambroxan (ambroxide)", 1.2, "warm ambergris-like glow on skin"),
    ("Base", "Ethylene brassylate", 6.0, "powdery white-musk softness"),
    ("Base", "Habanolide", 4.5, "clean, modern macrocyclic musk"),
    ("Base", "Benzyl salicylate", 3.5, "floral fixative; helps the heart last"),
    ("Base", "Cedarwood oil (Virginia)", 2.0, "dry woody structure"),
    ("Base", "Sandalwood accord (Ebanol/Bacdanol type)", 1.5, "creamy woody cushion"),
    ("Base", "Vanillin", 0.8, "gentle vanilla warmth, kept sheer"),
    ("Base", "Coumarin", 0.5, "tonka-like powdery sweetness"),
]


def build_entry() -> str:
    total = round(sum(pct for _, _, pct, _ in FORMULA), 10)
    assert total == 100.0, f"formula must sum to 100%, got {total}"

    lines = []
    lines.append("Mademoiselle at Dawn — a bright citrus-rose-patchouli recipe")
    lines.append("=" * 62)
    lines.append("")
    lines.append(
        "An original, inspired-by home-perfumery recipe evoking the style of a"
    )
    lines.append(
        "modern feminine eau de parfum built on sparkling citrus, a luminous"
    )
    lines.append(
        "rose-jasmine heart with a litchi glint, and a clean patchouli-musk"
    )
    lines.append(
        "base. This is NOT the real branded formula and must never be sold or"
    )
    lines.append("labelled as the brand — it is a hobbyist interpretation.")
    lines.append("")
    lines.append("The note pyramid")
    lines.append("----------------")
    lines.append(
        "Top:    bergamot, sweet orange and grapefruit — a fizzy, just-peeled"
    )
    lines.append("        citrus opening, kept modern and clean rather than sugary.")
    lines.append(
        "Heart:  rose (dewy, not powdery-old-fashioned) and jasmine sambac,"
    )
    lines.append(
        "        lit by a juicy litchi facet and transparent Hedione air."
    )
    lines.append(
        "Base:   light patchouli and vetiver over white musks, Iso E Super,"
    )
    lines.append(
        "        ambroxan and a sheer vanilla-tonka warmth. Chic, not heavy."
    )
    lines.append("")
    lines.append("How it wears, hour by hour")
    lines.append("--------------------------")
    lines.append(
        "First 15 minutes: a bright citrus fizz — bergamot and grapefruit"
    )
    lines.append(
        "over orange — with the litchi already peeking through. Hours 1-3:"
    )
    lines.append(
        "the rose-jasmine heart takes over, dewy and luminous rather than"
    )
    lines.append(
        "powdery, with the citrus still sparkling at the edges. Hours 3-6:"
    )
    lines.append(
        "patchouli and vetiver give it that tailored, slightly earthy chic"
    )
    lines.append(
        "while the white musks keep it clean. Hours 6-10: a soft skin scent"
    )
    lines.append(
        "of musk, ambroxan, sheer vanilla and the memory of rose. If your"
    )
    lines.append(
        "batch skips the litchi glint or turns muddy in the dry-down, see"
    )
    lines.append("the tuning notes near the end before changing anything else.")
    lines.append("")
    lines.append("Formula — percentages of the perfume concentrate (sums to 100%)")
    lines.append("----------------------------------------------------------------")
    lines.append(
        "Weigh everything; never count drops for the potent materials. The"
    )
    lines.append("right-hand column gives grams for a convenient 10 g trial batch.")
    lines.append("")
    current_phase = None
    for phase, material, pct, role in FORMULA:
        if phase != current_phase:
            phase_total = sum(p for ph, _, p, _ in FORMULA if ph == phase)
            lines.append(f"{phase} notes ({phase_total:.1f}% of concentrate):")
            current_phase = phase
        lines.append(f"  {pct:5.1f}%  {pct / 10:4.2f} g   {material} — {role}")
    lines.append(f"  {total:5.1f}%  {total / 10:4.2f} g   TOTAL CONCENTRATE")
    lines.append("")
    lines.append("Dilution")
    lines.append("--------")
    lines.append(
        "Dilute the finished concentrate to 18-20% in perfumer's alcohol"
    )
    lines.append(
        "(denatured ethanol for perfumery, or high-proof grain alcohol where"
    )
    lines.append(
        "legal). By weight for a trial: 2.0 g concentrate + 8.0 g alcohol ="
    )
    lines.append(
        "10 g at 20% (eau de parfum strength); 1.8 g + 8.2 g gives 18%, a"
    )
    lines.append(
        "little fresher and better for warm weather. For a 30 ml spray"
    )
    lines.append(
        "bottle, roughly 5.5-6 ml concentrate topped to 30 ml with alcohol"
    )
    lines.append("lands in the same range — weighing is still more accurate.")
    lines.append("")
    lines.append("Method, maceration and resting")
    lines.append("------------------------------")
    lines.append(
        "1. Weigh the base and heart materials into a clean glass beaker or"
    )
    lines.append(
        "   amber bottle first, then the top notes last (citrus is volatile)."
    )
    lines.append(
        "   Pre-dilute the trace materials so tiny amounts can actually be"
    )
    lines.append(
        "   weighed on a 0.01 g scale: for a 10 g batch, 0.02 g neat rose"
    )
    lines.append(
        "   oxide = 0.20 g of a 10% dilution in perfumer's alcohol or"
    )
    lines.append(
        "   dipropylene glycol, and 0.01 g ethyl maltol = 0.10 g of a 10%"
    )
    lines.append(
        "   dilution. Weigh the dilution, not the neat material, and note"
    )
    lines.append(
        "   the carrier in your batch record — at these levels it does not"
    )
    lines.append("   change the 18-20% final dilution in any meaningful way.")
    lines.append(
        "2. Stir or swirl until fully dissolved (vanillin and coumarin may"
    )
    lines.append("   need gentle warmth — a warm water bath, never direct heat).")
    lines.append(
        "3. Cap and rest the concentrate 48 hours to one week in a cool,"
    )
    lines.append("   dark place so the rose and patchouli marry.")
    lines.append(
        "4. Add the perfumer's alcohol, cap tightly, and macerate 2-4"
    )
    lines.append(
        "   weeks away from light and heat. Shake gently once a day for the"
    )
    lines.append("   first week, then leave it alone.")
    lines.append(
        "5. Test on a paper strip and on skin at days 1, 7, 14 and 28. The"
    )
    lines.append(
        "   citrus will soften, the rose will bloom, and the patchouli-musk"
    )
    lines.append(
        "   dry-down only becomes smooth after resting — do not judge or"
    )
    lines.append("   adjust the formula before at least two weeks.")
    lines.append(
        "6. If a slight haze or sediment appears, chill the bottle overnight"
    )
    lines.append(
        "   and filter through a coffee filter or lab filter paper before"
    )
    lines.append("   bottling.")
    lines.append("")
    lines.append("Bottling and wearing")
    lines.append("--------------------")
    lines.append(
        "Fill a clean glass atomiser (10-30 ml is ideal for a trial batch),"
    )
    lines.append(
        "leaving a small air gap, and label it with the name, date and"
    )
    lines.append(
        "dilution. Two to four sprays — neck, wrists, or lightly through"
    )
    lines.append(
        "hair — should project for the first 1-2 hours and leave a clean"
    )
    lines.append(
        "rose-patchouli-musk trail for 6-10 hours. Store upright, cool and"
    )
    lines.append("dark; expect it to keep improving for the first month.")
    lines.append("")
    lines.append("Tuning it to your taste")
    lines.append("-----------------------")
    lines.append(
        "- Too sharp or green? Cut rose oxide to 0.1% and add the difference"
    )
    lines.append("  to Hedione.")
    lines.append(
        "- Patchouli too earthy? Drop it to 6% and add 2.5% to Iso E Super"
    )
    lines.append("  for a cleaner, more modern dry-down.")
    lines.append(
        "- Want more sparkle? Raise bergamot to 12% and trim ethylene"
    )
    lines.append("  brassylate by 2%.")
    lines.append(
        "Change one variable at a time and keep written batch notes."
    )
    lines.append("")
    lines.append("Safety note")
    lines.append("-----------")
    lines.append(
        "For personal, hobby use only. Patch-test on the inner elbow and"
    )
    lines.append(
        "wait 24 hours before wearing; stop use if irritation occurs. Keep"
    )
    lines.append(
        "away from eyes, broken skin, children and pets; the finished"
    )
    lines.append(
        "perfume is flammable until dry. IFRA limits and allergen rules"
    )
    lines.append(
        "(for example for citral, geraniol, citronellol, coumarin and"
    )
    lines.append(
        "hydroxycitronellal) vary by product category and change over time —"
    )
    lines.append(
        "check the current IFRA standards and your supplier's safety data"
    )
    lines.append(
        "sheets before making anything for anyone else. FCF bergamot reduces"
    )
    lines.append(
        "phototoxicity risk but does not remove the need for care in sun."
    )
    lines.append(
        "Never sell or gift this as the branded perfume; 'inspired by' is"
    )
    lines.append("the honest description.")
    lines.append("")
    return "\n".join(lines)


def main() -> None:
    text = build_entry()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(text, end="")


if __name__ == "__main__":
    main()
