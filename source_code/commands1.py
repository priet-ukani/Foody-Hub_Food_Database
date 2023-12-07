from utils import connectAndSendQuery

# (c) Aggregate Queries:
def exec_retrieval_aggregate(command_number: int, options: dict[str, str]) -> tuple[int, list[dict[str, str]]]:
    status: int = 0
    ans: list[dict[str, str]] = []

    offset = 1

    for x in ['food_item_name', 'brand_name', 'restaurant_name']:
        if x not in options:
            options[x] = ""

    aggregate_query_templates: tuple[str, ...] = (
        # •List the Names and Time Taken of the shortest and longest time-taking Techniques used to prepare the Food Item X.
        f"SELECT P.Technique_used_name AS \"Name of Technique Used\", P.Time_taken_minutes AS \"Time Taken\" FROM Preparation AS P WHERE P.Food_item_name = \"{options['food_item_name']}\" AND P.Time_taken_minutes IN ((SELECT MAX(P.Time_taken_minutes) FROM Preparation AS P WHERE P.Food_item_name = \"{options['food_item_name']}\") UNION ALL (SELECT MIN(P.Time_taken_minutes) FROM Preparation AS P WHERE P.Food_item_name = \"{options['food_item_name']}\"));",

        # •List the number of Food Items produced by brand X.
        f"SELECT COUNT(*) AS \"Number of Food Items\" FROM Brand_food_item_manufactures AS B WHERE B.Brand_name = \"{options['brand_name']}\";",

        # •List the average Time Taken to produce any Food Item served by the Famous Restaurant X.
        f"SELECT AVG(tempsum) AS \"Average Time Taken\" FROM (SELECT SUM(P.Time_taken_minutes) AS tempsum FROM Preparation AS P JOIN Restaurant_cuisine_served AS R ON R.Cuisine_served = P.Cuisine_name WHERE R.Branch_Name = \"{options['restaurant_name']}\" GROUP BY P.Food_item_name) AS temp;"
    )

    status, ans = connectAndSendQuery(aggregate_query_templates[command_number - offset])

    return status, ans


# (d) Search Queries:
def exec_retrieval_search(command_number: int, options: dict[str, str]) -> tuple[int, list[dict[str, str]]]:
    status: int = 0
    ans: list[dict[str, str]] = []

    offset = 4

    for x in ['nutrient_name', 'chef_substr', 'technique_str', 'cuisine_str']:
        if x not in options:
            options[x] = ""

    # do sth
    search_query_templates: tuple[str, ...] = (
        # •List the Names of all Ingredients which have Vitamins as Major Nutrients.
        # (This is a partial text match in a multi-valued attribute where
        # we search for “Vitamin” and it matches with “Vitamin C” or “Vitamin
        # K”, etc.)
        f"SELECT DISTINCT I.Ingredient_name AS \"Ingredient Name\" FROM Ingredient_nutrients AS I WHERE I.Nutrient LIKE \"{options['nutrient_name']}%\";",

        # •List the Cuisines served by those Famous Restaurants whose Head Chef’s first name contains the substring “XYZ”
        # '''(X, Y and Z are placeholders for English alphabets).'''
        f"SELECT DISTINCT R.Cuisine_served AS \"Cuisine Served\" FROM Restaurant_cuisine_served AS R NATURAL JOIN Famous_restaurants AS F WHERE F.Head_chef_first_name LIKE \"%{options['chef_substr']}%\";",

        # •List the Names of the Food Items in whose preparation the Equipments used in the Techniques employed have the substring X in them and whose Cuisines contain the substring Y in their Names
        # '''(X and Y are placeholders for English alphabets; this is based on the Preparation
        # relationship type).'''(technique_char, cuisine_char)
        f"SELECT P.Food_item_name AS \"Name of the Food Item\" FROM Preparation AS P, Technique AS T WHERE P.Technique_used_name = T.Name AND T.Equipment_used LIKE \"%{options['technique_str']}%\" AND P.Cuisine_name LIKE \"%{options['cuisine_str']}%\";"
    )

    status, ans = connectAndSendQuery(search_query_templates[command_number - offset])

    return status, ans


# 2. Analysis Queries
def exec_analysis(command_number: int, options: dict[str, str]) -> tuple[int, list[dict[str, str]]]:
    status: int = 0
    ans: list[dict[str, str]] = []

    offset = 7

    for x in ['food_item_name', 'isVeg', 'star_count']:
        if x not in options:
            options[x] = ""

    # do sth
    analysis_query_templates: tuple[str, ...] = (
        # •List the Major Nutrients provided by the Ingredients of Food Item X.
        f"SELECT DISTINCT I.Nutrient AS Nutrient FROM Ingredient_nutrients AS I, (Food_item AS F JOIN Food_item_constitutes_of AS C ON F.Name = C.Food_item_name) WHERE C.Ingredient_name = I.Ingredient_name AND F.Name = \"{options['food_item_name']}\";",

        # •List the Major Nutrients of all Food Items which are Veg or
        # '''Non-Veg (Analysis and not projection since checking for vegan food items
        # requires looking at their ingredients).'''
        f"SELECT DISTINCT I.Nutrient AS Nutrient FROM Ingredient_nutrients AS I, (Food_item AS F JOIN Food_item_constitutes_of AS C ON F.Name = C.Food_item_name) WHERE C.Ingredient_name = I.Ingredient_name AND F.IsItVeg = {options['isVeg']};",

        # •List the Names of the Food Items, along with their respective restaurant served by Famous Restaurants with at least N Michelin Stars.
        f"SELECT P.Food_item_Name AS \"Name of the Food Item\", F.Branch_Name AS \"Branch Name\" FROM Preparation AS P, (Restaurant_cuisine_served AS R NATURAL JOIN Famous_restaurants AS F) WHERE P.Cuisine_name = R.Cuisine_served AND F.Michelin_stars >= {options['star_count']};"
    )

    status, ans = connectAndSendQuery(analysis_query_templates[command_number - offset])

    return status, ans
