from utils import connectAndSendQuery

# 3. Modification Queries
'''(a) Insertion Operations : User will be able to insert new entities (records)
and their relationships, or just insert new relationships between existing
entities. The user will be prompted for additional information if there are
dependencies (like relationships).
'''


def exec_modification_insertion(command_number: int, options: dict[str, str]) -> tuple[int, list[dict[str, str]]]:
    status: int = 0
    ans: list[dict[str, str]] = []

    offset = 25

    for key in ("Country_name", "Ingredient_produced", "Cuisine_name", "Colonized_country_name", "Soil_type", "Climate",
                "Ingredient_name", "Ingredient_type", "Soil_required", "Organisation_name", "ceo_fname", "ceo_lname",
                "year_of_origin", "oversees_country", "Technique_name", "Equipment_used", "Source_ingredient_name",
                "Product_ingredient_name", "Chef_fname", "Chef_lname", "Specialised_cuisine", "Brand_name", "Food_Item_manufactured"):
        if key not in options:
            options[key] = ""
        elif key != "year_of_origin" and options[key] != "NULL":
            options[key] = '"' + options[key] + '"'
        elif key == "year_of_origin":
            options[key] = str(options[key])

    # do sth
    insertion_query_templates: tuple[str, ...] = (
        # 25 •Insert a Country with all it's values
        f"INSERT INTO Country VALUES({options['Country_name']}, {options['Ingredient_produced']}); INSERT INTO Cuisine VALUES({options['Cuisine_name']}, {options['Country_name']});INSERT INTO Colonising VALUES({options['Colonized_country_name']}, {options['Country_name']});INSERT INTO Country_soil_type VALUES({options['Country_name']}, {options['Soil_type']}); INSERT INTO Country_climate VALUES({options['Country_name']}, {options['Climate']});",
        # 26 •Insert a new ingredient with all it's values
        f"INSERT INTO Ingredient VALUES({options['Ingredient_name']}, {options['Ingredient_type']}); INSERT INTO Ingredient_soil_required VALUES({options['Ingredient_name']}, {options['Soil_required']});",
        # 27 •Insert a new Organisation
        f"INSERT INTO Organisation VALUES({options['Organisation_name']}, {options['ceo_fname']}, {options['ceo_lname']}, {options['year_of_origin']}, {options['oversees_country']});",
        # 28 •Insert a Processed using technique relationship.
        f"INSERT INTO Processed_using VALUES({options['Source_ingredient_name']}, {options['Product_ingredient_name']}, {options['Technique_name']});",
        # 29 •Insert a Specializes relationship if a Famous Chef adds a new Cuisine to their skills.
        # can only take first name bit of error here :(
        f"INSERT INTO Specialised_chef VALUES({options['Chef_fname']}, {options['Chef_lname']}, {options['Specialised_cuisine']});",
        # 30 •Insert a Manufactures relationship if a Brand starts producing some Food Item.
        f"INSERT INTO Brand_food_item_manufactures VALUES({options['Brand_name']}, {options['Food_Item_manufactured']});"
    )
    print(insertion_query_templates[command_number - offset])
    status, ans = connectAndSendQuery(insertion_query_templates[command_number - offset])

    return status, ans


'''(b) Updation Operations 
The user will be able to update certain details (attributes) of entities.'''


def exec_modification_updation(command_number: int, options: dict[str, str]) -> tuple[int, list[dict[str, str]]]:
    status: int = 0
    ans: list[dict[str, str]] = []

    offset = 22

    for key in ["old_climate", "new_climate", "country_name", "new_michelin_stars", "name", "street", "city", "state", "country",
                "new_owner_fname", "new_owner_lname"]:
        if key not in options:
            options[key] = "" if key != "new_michelin_stars" else 0
            
    print(command_number)
    
    # do sth
    updation_query_templates: tuple[str, ...] = (
        # 22•Update the Climate of a Country that may have changed due to say climate change.
        f"UPDATE Country_climate SET Climate = \"{options['new_climate']}\" WHERE Country = \"{options['country_name']}\" AND Climate = \"{options['old_climate']}\";",
        # 23•Update the Michelin Stars of a Famous Restaurant if their count changes.
        f"UPDATE Famous_restaurants SET Michelin_stars = {int(options['new_michelin_stars'])} WHERE Branch_Name = \"{options['name']}\" AND Branch_Location_street = \"{options['street']}\" AND Branch_Location_city = \"{options['city']}\" AND Branch_Location_state = \"{options['state']}\" AND Branch_Location_country = \"{options['country']}\";",
        # 24•Update the Owner of a Famous Restaurant if they change.
        f"UPDATE Famous_restaurants SET Owner_first_name = \"{options['new_owner_fname']}\", Owner_last_name = \"{options['new_owner_lname']}\" WHERE Branch_Name = \"{options['name']}\" AND Branch_Location_street = \"{options['street']}\" AND Branch_Location_city = \"{options['city']}\" AND Branch_Location_state = \"{options['state']}\" AND Branch_Location_country = \"{options['country']}\";"
    )

    print(updation_query_templates[command_number - offset])
    status, ans = connectAndSendQuery(updation_query_templates[command_number - offset])

    return status, ans
