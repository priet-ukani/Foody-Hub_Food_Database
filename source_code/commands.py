from utils import connectAndSendQuery
from commands1 import *
from commands2 import *


# library to parse passed commands from CLI and to issue them to SQL DB

# import this function in the main file
def execute_command(command_number: int, options: dict[str, str]) -> tuple[int, list[dict[str, str]]]:
    status: int = 0
    ans: list[dict[str, str]] = []

    match command_number:
        case 1 | 2 | 3:
            status, ans = exec_retrieval_aggregate(command_number, options)
        case 4 | 5 | 6:
            status, ans = exec_retrieval_search(command_number, options)
        case 7 | 8 | 9:
            status, ans = exec_analysis(command_number, options)
        case 10 | 11 | 12:
            status, ans = exec_retrieval_selection(command_number, options)
        case 13 | 14 | 15:
            status, ans = exec_retrieval_projection(command_number, options)
        case 16 | 17 | 18 | 19 | 20 | 21:
            status, ans = exec_modification_deletion(command_number, options)
        case 22 | 23 | 24:
            status, ans = exec_modification_updation(command_number, options)
        case 25 | 26 | 27 | 28 | 29 | 30:
            status, ans = exec_modification_insertion(command_number, options)
    ''' pass the number chosen by the user from the menu list (rn assuming to be in order as in phase1.pdf)
    and the dictionary of field - value mappings 
    
    e.g. "Compare the Major Nutrients provided by Food Item X1 from the Country Y1 with those provided by Food Item X2 from the Country Y2."
    Then dictionary should be like { "food_item_1" : [str],
    "country_1" : [str],
    "food_item_2" : [str], 
    "country_2" : [str]
    }'''
    return (status, ans)


# will use the format() method of strings to generate sql strings
# for now maintain the query template of each kind of query (for each of the below functions) in a tuple of such strings
# index this list by command_number, and pass options to .format() called on the template
# use named variables in the formatted string for ease (and sanity)

# 1(c) Selection Queries:
# •List the details of all Food Items of Type X.
# •List all the Techniques taking more Time than N. --> remove this query as it is obsolete since we moved time_taken from Technique entity to Preparation relationship
def exec_retrieval_selection(command_number: int, options: dict[str, str]) -> tuple[int, list[dict[str, str]]]:
    status: int = 0
    ans: list[dict[str, str]] = []

    offset = 10

    for key in ("nutrient", "decade", "country_of_birth"):
        if key not in options:
            options[key] = ""

    selection_query_templates: tuple[str, ...] = (
        # 10 •List the details of all Ingredients that provide the Major Nutrient X. {nutrient}
        f"SELECT I.Name AS \"Ingredient\", \"{options['nutrient']}\" AS \"Nutrient\", I.Type AS \"Type\", C.Cropping_season AS \"Cropping Season\", S.Soil_required AS \"Soil Required\"\
            FROM (Ingredient I LEFT OUTER JOIN Ingredient_cropping_season C ON I.Name = C.Ingredient_name)\
                LEFT OUTER JOIN Ingredient_soil_required S ON I.Name = S.Ingredient_name\
            WHERE I.Name IN (SELECT Ingredient_name FROM Ingredient_nutrients WHERE Nutrient = \"{options['nutrient']}\");",
        # 11 •List the details of all Famous Restaurants which were established in the decade X. {decade}
        f"SELECT \
            Owner_first_name AS \"Owner's First Name\", \
            Owner_last_name AS \"Owner's Last Name\",\
            Head_chef_first_name AS \"Head Chef's First Name\",\
            Head_chef_last_name AS \"Head Chef's Last Name\",\
            Branch_Name AS \"Restaurant Name\",\
            Branch_Location_street AS \"Street\",\
            Branch_Location_city AS \"City\",\
            Branch_Location_state AS \"State\",\
            Branch_Location_country AS \"Country\",\
            Michelin_stars AS \"Michelin Stars\",\
            Year_of_establishment AS \"Established in\" \
        FROM Famous_restaurants WHERE Year_of_establishment BETWEEN ({options['decade']} DIV 10)*10 AND ({options['decade']} DIV 10)*10+9 ORDER BY Year_of_establishment;",
        # 12 •List the details of all Famous Chefs born in the Country X. {country_of_birth}
        f"SELECT  First_name AS \"First Name\", Last_name AS \"Last Name\", DOB AS \"Date of Birth\", born_in_country AS \"Country of Birth\"\
            FROM Famous_chef WHERE born_in_country = \"{options['country_of_birth']}\";"
    )

    status, ans = connectAndSendQuery(selection_query_templates[command_number - offset])

    return status, ans


# 1(b) Projection Queries:
def exec_retrieval_projection(command_number: int, options: dict[str, str]) -> tuple[int, list[dict[str, str]]]:
    status: int = 0
    ans: list[dict[str, str]] = []

    offset = 13

    for key in ("cropping_season", "year_of_establishment", "equipment"):
        if key not in options:
            options[key] = ""

    projection_query_templates: tuple[str, ...] = (
        # 13 •List the Names of all Ingredients that can grow in the Cropping Season X. {cropping_season}
        f"SELECT I.Name AS \"Ingredient Name\" FROM Ingredient I JOIN Ingredient_cropping_season C ON I.Name = C.Ingredient_name WHERE C.Cropping_season = \"{options['cropping_season']}\";",
        # 14 •List the Names and Michelin Stars of all Famous Restaurants started in the Year N. {year_of_establishment}
        f"SELECT Branch_name AS \"Name\",\
            Branch_Location_street AS \"Street\",\
            Branch_Location_city AS \"City\",\
            Branch_Location_state AS \"State\",\
            Branch_Location_country AS \"Country\",\
            Michelin_stars AS \"Michelin Stars\" \
        FROM Famous_restaurants WHERE Year_of_establishment = {options['year_of_establishment']};",
        # 15 •List the Names of all Techniques that use the Equipment X. {equipment}
        f"SELECT Name AS \"Technique\" FROM Technique WHERE Equipment_used = \"{options['equipment']}\";"
    )

    status, ans = connectAndSendQuery(projection_query_templates[command_number - offset])

    return status, ans


# 3(c) Deletion Operations
'''Deleting an entity will also automatically delete the relationships it had
with other entities.
i. Entities:'''


# •Delete a Famous Restaurant if it closes shop.
def exec_modification_deletion(command_number: int, options: dict[str, str]) -> tuple[int, list[dict[str, str]]]:
    status: int = 0
    ans: list[dict[str, str]] = []

    offset = 16

    for key in (
    "country", "brand", "first_name", "last_name", "country", "ingredient", "branch", "street", "city", "state",
    "cuisine", "food_item"):
        if key not in options:
            options[key] = ""

    deletion_query_templates: tuple[str, ...] = (
        # i. Entities:
        # 16 •Delete a Country X if it no longer exists, like Tuvalu won’t in like a 100 years. {country}
        f"DELETE FROM Country WHERE Name = \"{options['country']}\";",
        # 17 •Delete a Brand X if it no longer Manufactures any Food Items (like Brown and Polson did for butter). {brand}
        f"DELETE FROM Brand WHERE Name = \"{options['brand']}\";",
        # 18 •Delete a Famous Chef X if they die. {first_name, last_name}
        f"DELETE FROM Famous_chef WHERE First_name = \"{options['first_name']}\" AND Last_name = \"{options['last_name']}\";",
        # ii. Relationships:
        # 19 •Delete a Produces relationship if a Country X no longer produces some Ingredient Y. {country, ingredient}
        f"DELETE FROM Country WHERE Name = \"{options['country']}\" AND Ingredient_produced = \"{options['ingredient']}\";",
        # 20 •Delete a Serves relationship if a Famous Restaurant X no longer serves some Cuisine Y. {branch, street, city, state, country, cuisine}
        f"DELETE FROM Restaurant_cuisine_served \
        WHERE Branch_Name = \"{options['branch']}\" AND Branch_Location_street = \"{options['street']}\" AND Branch_Location_city = \"{options['city']}\" AND Branch_Location_state = \"{options['state']}\" AND Branch_Location_country = \"{options['country']}\" \
        AND Cuisine_served = \"{options['cuisine']}\";",
        # 21 •Delete a Manufactures relationship if a Brand X stops producing a Food Item Y. {brand, food_item}
        f"DELETE FROM Brand_food_item_manufactures WHERE Brand_name = \"{options['brand']}\" AND Food_item_manufactured_name = \"{options['food_item']}\";"
    )

    status, ans = connectAndSendQuery(deletion_query_templates[command_number - offset])

    return status, ans
