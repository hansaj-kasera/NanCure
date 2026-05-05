import random

# Expanded food database (per 100g)
foods = {
    "veg": {
        "protein": [
            {"name": "paneer", "protein": 18},
            {"name": "tofu", "protein": 8},
            {"name": "soya chunks", "protein": 52},
            {"name": "lentils (dal)", "protein": 9}
        ],
        "carbs": [
            {"name": "rice", "carbs": 28},
            {"name": "roti", "carbs": 20},
            {"name": "oats", "carbs": 66},
            {"name": "sweet potato", "carbs": 20}
        ],
        "fats": [
            {"name": "almonds", "fats": 50},
            {"name": "peanuts", "fats": 49},
            {"name": "ghee", "fats": 100}
        ]
    },

    "nonveg": {
        "protein": [
            {"name": "chicken breast", "protein": 27},
            {"name": "eggs", "protein": 13},
            {"name": "fish", "protein": 22}
        ],
        "carbs": [
            {"name": "rice", "carbs": 28},
            {"name": "potato", "carbs": 17},
            {"name": "oats", "carbs": 66},
            {"name": "bread", "carbs": 49}
        ],
        "fats": [
            {"name": "butter", "fats": 81},
            {"name": "olive oil", "fats": 100},
            {"name": "nuts", "fats": 50}
        ]
    }
}

# 🔥 Unit conversion (practical)
def get_unit_info(food_name, grams):
    conversions = {
        "eggs": ("eggs", 50),
        "rice": ("cups", 150),
        "roti": ("rotis", 40),
        "oats": ("bowls", 80),
        "bread": ("slices", 30),
        "chicken breast": ("servings", 100),
        "fish": ("servings", 100),
        "paneer": ("servings", 100),
        "tofu": ("servings", 100),
        "potato": ("pieces", 150),
        "sweet potato": ("pieces", 130),
        "ghee": ("tsp", 5),
        "butter": ("tbsp", 14),
        "nuts": ("handfuls", 30),
        "almonds": ("pieces", 10),
        "peanuts": ("handfuls", 30)
    }

    if food_name in conversions:
        unit, grams_per_unit = conversions[food_name]
        count = max(1, round(grams / grams_per_unit))
        return count, unit

    return None, None


# 🔥 HARD LIMITS (fix unrealistic diet)
limits = {
    "roti": 300,
    "rice": 400,
    "oats": 120,
    "eggs": 300,
    "paneer": 250,
    "tofu": 300,
    "soya chunks": 100,
    "ghee": 20,
    "butter": 20,
    "nuts": 30,
    "almonds": 30,
    "peanuts": 30
}


def calculate_macros(calories, weight):
    protein = weight * 2
    fats = (calories * 0.25) / 9
    carbs = (calories - (protein * 4 + fats * 9)) / 4
    return protein, carbs, fats


def split_across_foods(target, food_list, macro_key):
    chosen = random.sample(food_list, min(4, len(food_list)))

    results = []
    split_ratio = [0.4, 0.3, 0.2, 0.1]

    for i, food in enumerate(chosen):
        macro_value = food[macro_key]
        portion = target * split_ratio[i]
        qty = (portion / macro_value) * 100

        # 🔥 Apply limits
        if food["name"] in limits:
            qty = min(qty, limits[food["name"]])

        count, unit = get_unit_info(food["name"], qty)

        results.append({
            "food": food["name"],
            "quantity": round(qty),
            "count": count,
            "unit": unit
        })

    return results


def generate_diet(calories, weight, diet_type):
    protein_target, carbs_target, fats_target = calculate_macros(calories, weight)

    selected = foods[diet_type]

    protein_items = split_across_foods(protein_target, selected["protein"], "protein")
    carb_items = split_across_foods(carbs_target, selected["carbs"], "carbs")
    fat_items = split_across_foods(fats_target, selected["fats"], "fats")

    return protein_items + carb_items + fat_items