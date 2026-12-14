"""AI Recipe Inventor - invents dishes from ingredients you already have."""
from collections import Counter

# Each template: name, required core, optional boosters, cuisine, time, steps
TEMPLATES = [
    {"name": "Masala Veggie Skillet", "core": {"potato", "onion", "tomato"},
     "optional": {"peas", "capsicum", "ginger", "garlic", "chilli"}, "cuisine": "Indian",
     "minutes": 25, "method": "sauté onion and spices, add vegetables, simmer until tender"},
    {"name": "Creamy Pasta Primavera", "core": {"pasta", "milk", "cheese"},
     "optional": {"capsicum", "corn", "garlic", "butter", "broccoli"}, "cuisine": "Italian",
     "minutes": 20, "method": "boil pasta, make a cheese sauce, toss with sautéed vegetables"},
    {"name": "Egg Fried Rice Bowl", "core": {"rice", "egg", "onion"},
     "optional": {"peas", "carrot", "soy sauce", "spring onion", "garlic"}, "cuisine": "Asian",
     "minutes": 15, "method": "scramble egg, stir-fry rice and vegetables on high heat"},
    {"name": "Chickpea Spinach Curry", "core": {"chickpeas", "spinach", "tomato"},
     "optional": {"onion", "garlic", "ginger", "coconut milk"}, "cuisine": "Indian",
     "minutes": 30, "method": "simmer chickpeas in spiced tomato gravy, wilt in spinach"},
    {"name": "Banana Oat Pancakes", "core": {"banana", "oats", "egg"},
     "optional": {"milk", "honey", "cinnamon", "peanut butter"}, "cuisine": "Breakfast",
     "minutes": 12, "method": "blend batter, pan-fry small pancakes until golden"},
    {"name": "Paneer Tikka Wrap", "core": {"paneer", "tortilla", "yogurt"},
     "optional": {"capsicum", "onion", "mint", "tomato"}, "cuisine": "Fusion",
     "minutes": 22, "method": "marinate and grill paneer, wrap with salad and mint yogurt"},
    {"name": "Lentil Soup Pot", "core": {"lentils", "carrot", "onion"},
     "optional": {"garlic", "celery", "tomato", "lemon"}, "cuisine": "Continental",
     "minutes": 35, "method": "pressure-cook lentils with vegetables, finish with lemon"},
    {"name": "Avocado Chickpea Toast", "core": {"bread", "avocado", "chickpeas"},
     "optional": {"lemon", "chilli", "tomato", "seeds"}, "cuisine": "Cafe",
     "minutes": 10, "method": "toast bread, smash avocado, top with spiced chickpeas"},
]

SUBSTITUTES = {"paneer": "tofu", "milk": "oat milk", "cheese": "nutritional yeast",
               "egg": "flax egg", "butter": "olive oil", "yogurt": "coconut yogurt"}


def normalise(ingredients):
    return {i.strip().lower() for i in ingredients if i.strip()}


def score_recipe(template, pantry):
    core_hit = template["core"] & pantry
    opt_hit = template["optional"] & pantry
    if not core_hit:
        return None
    coverage = len(core_hit) / len(template["core"])
    score = round(coverage * 70 + len(opt_hit) * 6 - template["minutes"] * 0.2, 1)
    return {"recipe": template, "score": score, "have": sorted(core_hit | opt_hit),
            "missing": sorted(template["core"] - pantry),
            "coverage_pct": round(coverage * 100)}


def invent(pantry, top_n=3):
    pantry = normalise(pantry)
    ranked = [r for r in (score_recipe(t, pantry) for t in TEMPLATES) if r]
    return sorted(ranked, key=lambda r: r["score"], reverse=True)[:top_n]


def shopping_list(results):
    missing = Counter()
    for r in results:
        missing.update(r["missing"])
    return missing.most_common()


def main():
    pantry = ["potato", "onion", "tomato", "peas", "rice", "egg", "garlic",
              "pasta", "milk", "cheese", "capsicum", "banana", "oats"]
    print("AI Recipe Inventor")
    print("Pantry:", ", ".join(sorted(pantry)))
    results = invent(pantry)
    for i, r in enumerate(results, 1):
        t = r["recipe"]
        print(f"\n{i}. {t['name']} ({t['cuisine']}, {t['minutes']} min) - match {r['coverage_pct']}% score {r['score']}")
        print("   Using:", ", ".join(r["have"]))
        print("   Missing:", ", ".join(r["missing"]) or "nothing - cook now!")
        print("   Method:", t["method"].capitalize() + ".")
        subs = [f"{m} -> {SUBSTITUTES[m]}" for m in r["missing"] if m in SUBSTITUTES]
        if subs:
            print("   Substitutes:", "; ".join(subs))
    print("\nSmart shopping list (unlocks most recipes):")
    for item, count in shopping_list(results):
        print(f"  - {item}: needed by {count} recipe(s)")


if __name__ == "__main__":
    main()
