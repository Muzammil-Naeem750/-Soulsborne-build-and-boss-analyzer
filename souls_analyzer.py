# Soulsborne Stat Soft-Cap & Boss Weakness Analyzer (Pure Python)

BOSS_Weakness = {
    "Malenia, Blade of Miquella": {"weakness": "Fire / Poison", "resistance": "Scarlet Rot / Freeze", "Difficulty": 10},
    "Promised Consort Radahn": {"weakness": "Scarlet Rot / Freeze", "resistance": "Holy / Poison", "Difficulty": 10},
    "Midra, Lord of Frenzied Flame": {"weakness": "Scarlet Rot / Freeze", "resistance": "Fire / Madness", "Difficulty": 8},
    "Ludwig, The Holy Blade": {"weakness": "Poison / Fire", "resistance": "Bleed / Freeze", "Difficulty": 7},
    "Gehrman, The First Hunter": {"weakness": "Fire / Poison", "resistance": "Bleed", "Difficulty": 5}
}


def check_soft_cap(stat_name, level):
    soft_caps = {
        "Vigor": (40, 60),
        "Strength": (55, 80),
        "Dexterity": (55, 80),
        "Intelligence": (60, 80),
        "Arcane": (45, 80),
    }
    first_cap, hard_cap = soft_caps.get(stat_name, (50, 80))

    if level < first_cap:
        return f"Under Soft Cap ({first_cap - level} pts left for optimal scaling)"
    elif level < hard_cap:
        return f"Past First Soft Cap ({first_cap}) -> Diminishing returns active"
    else:
        return f"At/Above Hard Cap ({hard_cap}) -> Minimal gain per Rune/Echo"


def calculate_ar_estimate(base_damage, scaling_grade, stat_level):
    grade_multipliers = {"S": 1.45, "A": 1.20, "B": 0.95, "C": 0.70, "D": 0.45}
    mult = grade_multipliers.get(scaling_grade.upper(), 0.50)

    # Diminishing returns curve after level 60
    if stat_level <= 60:
        effective_stat = stat_level
    else:
        effective_stat = 60 + (stat_level - 60) * 0.35

    bonus_damage = round(base_damage * mult * (effective_stat / 100), 1)
    return round(base_damage + bonus_damage, 1)


def analyze_boss_matchup(boss_name, weapon_element):
    boss = BOSS_Weakness.get(boss_name)
    if not boss:
        return "Boss not found in database."

    if weapon_element.lower() in boss["weakness"].lower():
        verdict = "OPTIMAL MATCHUP — Boss is directly weak to your affinity!"
    elif weapon_element.lower() in boss["resistance"].lower():
        verdict = "DANGER — Boss heavily resists your weapon affinity!"
    else:
        verdict = "NEUTRAL MATCHUP — Standard damage output."

    return (
        f"Boss: {boss_name} (Threat: {boss['Difficulty']}/10)\n"
        f"  Weakness   : {boss['weakness']}\n"
        f"  Resistance : {boss['resistance']}\n"
        f"  Verdict    : {verdict}"
    )


def main():
    print("=== Soulsborne Build & Boss Matchup Analyzer ===\n")

    # 1. Check Character Stat Soft Caps
    build = {"Vigor": 55, "Dexterity": 65, "Arcane": 45}
    print("--- Character Stat Soft-Cap Audit ---")
    for stat, lvl in build.items():
        print(f"  {stat:<12} (Lv {lvl}): {check_soft_cap(stat, lvl)}")

    # 2. Estimate Weapon Attack Rating (AR)
    total_ar = calculate_ar_estimate(base_damage=245, scaling_grade="A", stat_level=65)
    print(f"\n--- Weapon Scaling Estimate ---\n  Estimated Total AR: {total_ar}\n")

    # 3. Evaluate Boss Matchup
    print("--- Boss Affinity Matchup ---")
    print(analyze_boss_matchup("Malenia, Blade of Miquella", "Fire"))
    print()
    print(analyze_boss_matchup("Promised Consort Radahn", "Scarlet Rot"))


if __name__ == "__main__":
    main()
