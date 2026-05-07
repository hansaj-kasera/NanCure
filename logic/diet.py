# import random


# foods = {
#     "veg": {
#         "protein": [
#             {"name": "paneer", "protein": 18},
#             {"name": "tofu", "protein": 8},
#             {"name": "soya chunks", "protein": 52},
#             {"name": "lentils (dal)", "protein": 9}
#         ],

#         "carbs": [
#             {"name": "rice", "carbs": 28},
#             {"name": "roti", "carbs": 20},
#             {"name": "oats", "carbs": 66},
#             {"name": "sweet potato", "carbs": 20}
#         ],

#         "fats": [
#             {"name": "almonds", "fats": 50},
#             {"name": "peanuts", "fats": 49},
#             {"name": "ghee", "fats": 100}
#         ]
#     },

#     "nonveg": {
#         "protein": [
#             {"name": "chicken breast", "protein": 27},
#             {"name": "eggs", "protein": 13},
#             {"name": "fish", "protein": 22}
#         ],

#         "carbs": [
#             {"name": "rice", "carbs": 28},
#             {"name": "potato", "carbs": 17},
#             {"name": "oats", "carbs": 66},
#             {"name": "bread", "carbs": 49}
#         ],

#         "fats": [
#             {"name": "butter", "fats": 81},
#             {"name": "olive oil", "fats": 100},
#             {"name": "nuts", "fats": 50}
#         ]
#     }
# }


# def calculate_macros(calories, weight):
#     protein = weight * 2
#     fats = (calories * 0.25) / 9
#     carbs = (calories - (protein * 4 + fats * 9)) / 4

#     return protein, carbs, fats


# def get_unit(food, grams):

#     units = {
#         "roti": ("rotis", 40),
#         "rice": ("cups", 150),
#         "oats": ("bowls", 80),
#         "sweet potato": ("pieces", 130),
#         "eggs": ("eggs", 50),
#         "bread": ("slices", 30),
#     }

#     if food in units:
#         unit, per = units[food]
#         count = round(grams / per)

#         if count < 1:
#             count = 1

#         return f"{round(grams)}g ({count} {unit})"

#     return f"{round(grams)}g"


# def generate_diet(calories, weight, diet_type):

#     protein_target, carbs_target, fats_target = calculate_macros(calories, weight)

#     selected = foods[diet_type]

#     diet = []

#     used_foods = set()

#     # ---------------- PROTEIN ----------------

#     protein_foods = random.sample(selected["protein"], 2)

#     protein_split = protein_target / 2

#     for food in protein_foods:

#         qty = (protein_split / food["protein"]) * 100

#         if food["name"] == "paneer":
#             qty = min(qty, 150)
#         elif food["name"] == "tofu":
#             qty = min(qty, 180)
#         elif food["name"] == "soya chunks":
#             qty = min(qty, 60)
#         elif food["name"] == "lentils (dal)":
#             qty = min(qty, 250)
#         elif food["name"] == "eggs":
#             qty = min(qty, 250)
#         elif food["name"] == "chicken breast":
#             qty = min(qty, 250)
#         elif food["name"] == "fish":
#             qty = min(qty, 250)

#         diet.append({
#             "food": food["name"],
#             "quantity": get_unit(food["name"], qty)
#         })

#         used_foods.add(food["name"])

#     # ---------------- CARBS ----------------

#     carb_foods = random.sample(selected["carbs"], 2)

#     carb_split = carbs_target / 2

#     for food in carb_foods:

#         qty = (carb_split / food["carbs"]) * 100

#         if food["name"] == "rice":
#             qty = min(qty, 250)

#         elif food["name"] == "roti":
#             qty = min(qty, 240)

#         elif food["name"] == "oats":
#             qty = min(qty, 100)

#         elif food["name"] == "sweet potato":
#             qty = min(qty, 300)

#         diet.append({
#             "food": food["name"],
#             "quantity": get_unit(food["name"], qty)
#         })

#         used_foods.add(food["name"])

#     # ---------------- FATS ----------------

#     fat_food = random.choice(selected["fats"])

#     qty = 20

#     diet.append({
#         "food": fat_food["name"],
#         "quantity": get_unit(fat_food["name"], qty)
#     })

#     return diet




import random


FOODS_DB = {

    "veg": {

        "protein": [
            {"name": "paneer", "protein": 18, "carbs": 3, "fats": 20, "cap": 150},
            {"name": "tofu", "protein": 8, "carbs": 2, "fats": 5, "cap": 180},
            {"name": "soya chunks", "protein": 52, "carbs": 33, "fats": 1, "cap": 60},
            {"name": "lentils (dal)", "protein": 9, "carbs": 20, "fats": 1, "cap": 250}
        ],

        "carbs": [
            {"name": "rice", "protein": 3, "carbs": 28, "fats": 0, "cap": 250},
            {"name": "roti", "protein": 3.5, "carbs": 20, "fats": 1, "cap": 240},
            {"name": "oats", "protein": 13, "carbs": 66, "fats": 7, "cap": 100},
            {"name": "sweet potato", "protein": 2, "carbs": 20, "fats": 0, "cap": 300}
        ],

        "fats": [
            {"name": "almonds", "protein": 21, "carbs": 22, "fats": 50, "cap": 30},
            {"name": "peanuts", "protein": 26, "carbs": 16, "fats": 49, "cap": 30},
            {"name": "ghee", "protein": 0, "carbs": 0, "fats": 100, "cap": 20}
        ]
    },

    "nonveg": {

        "protein": [
            {"name": "chicken breast", "protein": 27, "carbs": 0, "fats": 3, "cap": 250},
            {"name": "eggs", "protein": 13, "carbs": 1, "fats": 11, "cap": 250},
            {"name": "fish", "protein": 22, "carbs": 0, "fats": 2, "cap": 250}
        ],

        "carbs": [
            {"name": "rice", "protein": 3, "carbs": 28, "fats": 0, "cap": 250},
            {"name": "potato", "protein": 2, "carbs": 17, "fats": 0, "cap": 300},
            {"name": "oats", "protein": 13, "carbs": 66, "fats": 7, "cap": 100},
            {"name": "bread", "protein": 9, "carbs": 49, "fats": 3, "cap": 150}
        ],

        "fats": [
            {"name": "butter", "protein": 1, "carbs": 0, "fats": 81, "cap": 20},
            {"name": "olive oil", "protein": 0, "carbs": 0, "fats": 100, "cap": 20},
            {"name": "nuts", "protein": 20, "carbs": 20, "fats": 50, "cap": 30}
        ]
    }
}


def calculate_macros(calories, weight):

    protein = weight * 2
    fats = (calories * 0.25) / 9
    carbs = (calories - (protein * 4 + fats * 9)) / 4

    return protein, carbs, fats


def get_unit(food, grams):

    units = {
        "roti": ("rotis", 40),
        "rice": ("cups", 150),
        "oats": ("bowls", 80),
        "sweet potato": ("pieces", 130),
        "potato": ("pieces", 150),
        "eggs": ("eggs", 50),
        "bread": ("slices", 30)
    }

    if food in units:

        unit, per = units[food]

        count = round(grams / per)

        if count < 1:
            count = 1

        return f"{round(grams)}g ({count} {unit})"

    return f"{round(grams)}g"


def generate_diet(calories, weight, diet_type):

    protein_target, carbs_target, fats_target = calculate_macros(calories, weight)

    remaining = {
        "protein": protein_target,
        "carbs": carbs_target,
        "fats": fats_target
    }

    selected = FOODS_DB[diet_type]

    diet = {}

    # ---------------- PROTEINS ----------------

    protein_pool = selected["protein"][:]
    random.shuffle(protein_pool)

    chosen_proteins = []

    soy_used = False

    for food in protein_pool:

        # avoid tofu + soya together
        if food["name"] in ["tofu", "soya chunks"]:

            if soy_used:
                continue

            soy_used = True

        chosen_proteins.append(food)

        if len(chosen_proteins) == 2:
            break

    protein_split = protein_target / 2

    for food in chosen_proteins:

        qty = (protein_split / food["protein"]) * 100

        qty = min(qty, food["cap"])

        remaining["protein"] -= (qty * food["protein"]) / 100
        remaining["carbs"] -= (qty * food["carbs"]) / 100
        remaining["fats"] -= (qty * food["fats"]) / 100

        diet[food["name"]] = qty

    # ---------------- CARBS ----------------

    carb_pool = selected["carbs"][:]
    random.shuffle(carb_pool)

    chosen_carbs = carb_pool[:2]

    carb_split = max(remaining["carbs"], 0) / 2

    for food in chosen_carbs:

        qty = (carb_split / food["carbs"]) * 100

        qty = min(qty, food["cap"])

        remaining["protein"] -= (qty * food["protein"]) / 100
        remaining["carbs"] -= (qty * food["carbs"]) / 100
        remaining["fats"] -= (qty * food["fats"]) / 100

        diet[food["name"]] = qty

    # ---------------- FATS ----------------

    fat_pool = selected["fats"][:]

    # avoid butter + olive oil weirdness
    fat_food = random.choice(fat_pool)

    qty = min(
        (max(remaining["fats"], 0) / fat_food["fats"]) * 100,
        fat_food["cap"]
    )

    diet[fat_food["name"]] = qty

    # ---------------- FORMAT OUTPUT ----------------

    final_diet = []

    for food_name, qty in diet.items():

        if qty < 5:
            continue

        final_diet.append({
            "food": food_name,
            "quantity": get_unit(food_name, qty)
        })

    return final_diet