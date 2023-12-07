from commands import execute_command
from utils import get_meta
from colorama import Fore, Back, Style

def print_line():
  print("--------------------")

# returns the command number
def prompt_categories() -> [int, dict[str, str]]:
  '''
  returns the command number and the arguments to be used by the backend for the given input
  '''
  print_line()
  print(Fore.BLUE)
  print("Would you like to perform:")
  print("1. Retrieval Queries")
  print("2. Analysis Queries")
  print("3. Modification Queries")
  print("4. Exit")
  print(Style.RESET_ALL)
  inp = -1
  while True:
    inp = input("Enter 1, 2, 3 or 4 to represent your choice: ")
    try:
      inp = int(inp)
    except ValueError:
      print(Fore.RED + "Please enter an int")
      print(Style.RESET_ALL)
      continue
    if(inp not in (1, 2, 3, 4)):
      print(Fore.RED + "Invalid choice, please try again")
      print(Style.RESET_ALL)
    else:
      print_line()
      break
  if inp == 1:
    return prompt_retrieve_queries()
  elif inp == 2:
    return prompt_analysis_queries()
  elif inp == 3:
    return prompt_modification_queries()
  else:
    return [-1, {}]

#############################################################################################
          ## RETRIEVE QUERIES
# selection is all details of some tuples
# projection displays eitherall or some
# aggregate is like ADD, SUM, COUNT(*) etc
# search searches for domain values
def prompt_retrieve_queries() -> [int, dict[str, str]]:
  '''
  1 -> Selection Queries\n
  2 -> Projection Queries\n
  3 -> Aggregate Queries\n
  4 -> Search Queries
  '''
  print_line()
  print(Fore.LIGHTCYAN_EX)
  print("Of the retrieval queries, would you like to perform:")
  print("1. Selection Queries")
  print("2. Projection Queries")
  print("3. Aggregate Queries")
  print("4. Search Queries")
  print(Style.RESET_ALL)
  inp = -1
  while True:
    inp = (input("Enter 1, 2, 3 or 4 to represent your choice: "))
    try:
      inp = int(inp)
    except ValueError:
      print(Fore.RED + "Please enter a valid number")
      print(Style.RESET_ALL)
      continue
    
    if(inp not in (1, 2, 3, 4)):
      print(Fore.RED + "Invalid choice, please try again")
      print(Style.RESET_ALL)
    else:
      print_line()
      break
    
  if inp == 1:
    return prompt_selection_queries()
  elif inp == 2:
    return prompt_projection_queries()
  elif inp == 3:
    return prompt_aggregate_queries()
  else:
    return prompt_search_queries()

def prompt_selection_queries() -> [int, dict[str, str]]:
  '''
  Returns the command number and arguments from the selection queries
  '''
  print_line()
  print(Fore.LIGHTMAGENTA_EX)
  print("Select one of the following queries: ")
  print("1. List the details of all ingredients that provide the Major Nutrient X")
  print("2. List the details of all Famous Restaurants which were established in the decade X")
  print("3. List the details of all Famous Chefs born in the country X")
  print(Style.RESET_ALL)
  
  args = {}
  command_num = -1
  while True:
    inp = (input("Enter 1, 2, or 3 to represent your choice: "))
    try:
      inp = int(inp)
    except ValueError:
      print(Fore.RED + "Please enter a number")
      print(Style.RESET_ALL)
      continue
    
    if inp == 1:
      nutrient = str(input("Enter the Major Nutrient X: "))
      args["nutrient"] = nutrient
      command_num = 10
      break
    elif inp == 2:
      while True:
        decade = (input("Enter the decade X: "))
        try:
          decade = int(decade)
        except ValueError:
          print(Fore.RED + f"{decade} is not a valid int")
          print(Style.RESET_ALL)
          continue
        break
      
      args["decade"] = decade
      command_num = 11
      break
    elif inp == 3:
      birth_country = str(input("Enter the country X: "))
      args["country_of_birth"] = birth_country
      command_num = 12
      break
    else:
      print(Fore.RED + "Invalid input, try again")
      print(Style.RESET_ALL)
  print_line()
  
  return [command_num, args]

def prompt_projection_queries() -> [int, dict[str, str]]:
  '''
  Returns command number and arguments for projection queries
  '''
  print_line()
  print(Fore.LIGHTMAGENTA_EX)
  print("Select one of the following queries: ")
  print("1. List the Names of all Ingredients that can grow in the cropping season X")
  print("2. List the Names and Michelin Stars of all Famous Restaurants started in the year N")
  print("3. List the Names of all Techniques that use the Equipment X")
  print(Style.RESET_ALL)
  
  args = {}
  command_num = -1
  while True:
    inp = (input("Enter 1, 2 or 3 to represent your choice: "))
    try:
      inp = int(inp)
    except ValueError:
      print(Fore.RED + "Enter a valid number")
      print(Style.RESET_ALL)
      continue
    
    if inp == 1:
      season = str(input("Enter the cropping season X: "))
      args["cropping_season"] = season
      command_num = 13
      break
    elif inp == 2:
      while True:
        year = (input("Enter the year N: "))
        try:
          year = int(year)
        except ValueError:
          print(Fore.RED + f"{year} is not a valid int")
          print(Style.RESET_ALL)
          continue
        break
      
      args["year_of_establishment"] = year
      command_num = 14
      break
    elif inp == 3:
      equipment = str(input("Enter the equpment X: "))
      args["equipment"] = equipment
      command_num = 15
      break
    else:
      print(Fore.RED + "Invalid choice, try again")
      print(Style.RESET_ALL)
  print_line()
  
  return [command_num, args]

def prompt_aggregate_queries() -> [int, dict[str, str]]:
  '''
  Returns command number and arguments for aggregate queries 
  '''
  print_line()
  print(Fore.LIGHTMAGENTA_EX)
  print("Select one of the following queries")
  print("1. List the Names and Time Taken of the shortest and longest time-taking Techniques used to prepare the Food Item X")
  print("2. List the number of Food Items produced by brand X")
  print("3. List the average Time Taken to produce any Food Item served by the famous restaurant X")
  print(Style.RESET_ALL)
  
  args = {}
  command_num = -1
  while True:
    inp = (input("Enter 1, 2 or 3 to represent your choice: "))
    try:
      inp = int(inp)
    except ValueError:
      print(Fore.RED + "Enter a valid number")
      print(Style.RESET_ALL)
      continue
    
    if inp == 1:
      food_item_name = str(input("Enter the Food Item X: "))
      args["food_item_name"] = food_item_name
      command_num = 1
      break
    elif inp == 2:
      brand_name = str(input("Enter the Brand, X: "))
      args["brand_name"] = brand_name
      command_num = 2
      break
    elif inp == 3:
      restaurant_name = str(input("Enter the Famous Restaurant, X: "))
      args["restaurant_name"] = restaurant_name
      command_num = 3
      break
    else:
      print(Fore.RED + "Invalid choice, try again")
      print(Style.RESET_ALL)
  print_line()
  
  return [command_num, args]

def prompt_search_queries() -> [int, dict[str, str]]:
  '''
  returns command number and arguments for search queries
  '''
  print_line()
  print(Fore.LIGHTMAGENTA_EX)
  print("Select one of the following queries: ")
  print("1. List the Names of all Ingredients which have X as Major Nutrients")
  print("2. List the Cuisines served by those Famous Restaurants whose Head Chef's first name contains the substring 'XYZ'")
  print("3. List the Names of the Food Items in whose preparation the Equipments used in the Techniques employed have the substring X in them and whose Cuisines contain the substring Y in their names")
  print(Style.RESET_ALL)
  
  args = {}
  command_num = -1
  while True:
    inp = (input("Enter 1, 2 or 3 to represent your choice: "))
    try:
      inp = int(inp)
    except ValueError:
      print(Fore.RED + "Enter a valid number")
      print(Style.RESET_ALL)
      continue
    
    if inp == 1:
      nutrient_name = str(input("Enter the Major Nutrient X: "))
      args["nutrient_name"] = nutrient_name
      command_num = 4
      break
    elif inp == 2:
      chef_substr = str(input("Enter the required substring in the Head Chef's first-name, 'XYZ': "))
      args["chef_substr"] = chef_substr
      command_num = 5
      break
    elif inp == 3:
      technique_char = str(input("Enter the substring required in the Technique, X: "))
      args["technique_char"] = technique_char
      cuisine_char = str(input("Enter the substring required in the Cuisine, Y: "))
      args["cuisine_char"] = cuisine_char
      command_num = 6
      break
    else:
      print(Fore.RED + "Invalid choice, try again")
      print(Style.RESET_ALL)
  print_line()
  
  return [command_num, args]

#####################################################################################
#####################################################################################
          # ANALYSIS QUERIES

def prompt_analysis_queries() -> [int, dict[str, str]]:
  '''
  returns command number and argument for analysis queries
  '''
  print_line()
  print(Fore.LIGHTMAGENTA_EX)
  print("Of the analysis queries, what would you like to perform: ")
  print("1. List the Major Nutrients provided by the Ingredients of Food Item X")
  print("2. List the Major Nutrients of all Food Items which are Veg or Non-Veg")
  print("3. List the Names of the Food Items (along with the respective restaurants) served by Famous Restaurants with at least N Michelin Stars")
  print(Style.RESET_ALL)
  
  command_num = -1
  args = {}
  while True:
    inp = (input("Enter 1, 2 or 3 to represent your choice: "))
    try:
      inp = int(inp)
    except ValueError:
      print(Fore.RED + "Enter a valid number")
      print(Style.RESET_ALL)
      continue
    
    if inp == 1:
      food_item_name = str(input("Enter the Food Item, X: "))
      args["food_item_name"] = food_item_name
      command_num = 7
      break
    elif inp == 2:
      isVeg = str(input("Enter Veg or Non-Veg (v for veg, anything else for non-veg): "))
      args["isVeg"] = 1 if isVeg.lower().strip() == 'v' else 0
      command_num = 8
      break
    elif inp == 3:
      while True:
        star_count = (input("Enter the number of michelin stars, N: "))
        try:
          star_count = int(star_count)
        except ValueError:
          print(Fore.RED + "Enter a valid number")
          print(Style.RESET_ALL)
          continue
        break
      args["star_count"] = star_count
      command_num = 9
      break
    else:
      print(Fore.RED + "Invalid choice, try again")
      print(Style.RESET_ALL)
  print_line()
  
  return [command_num, args]

#####################################################################################
#####################################################################################
          # MODIFICATION QUERIES

def prompt_modification_queries() -> [int, dict[str, str]]:
  '''
  returns command number and arguments or modification queries
  '''
  print_line()
  print(Fore.LIGHTMAGENTA_EX)
  print("Of the modification queries, would you like to perform: ")
  print("1. Insertion Operations")
  print("2. Updation Operations")
  print("3. Deletion Queries")
  print(Style.RESET_ALL)
  
  inp = -1
  while True:
    inp = (input("Enter 1, 2 or 3 to represent your choice: "))
    try:
      inp = int(inp)
    except ValueError:
      print(Fore.RED + "Enter a valid number")
      print(Style.RESET_ALL)
      continue
    
    if(inp not in (1, 2, 3)):
      print(Fore.RED + "Invalid choice, please try again")
      print(Style.RESET_ALL)
    else:
      print_line()
      break
  
  if inp == 1:
    return prompt_insertion_operations()
  elif inp == 2:
    return prompt_updation_operations()
  else:
    return prompt_deletion_operations()

# get the command number required
def prompt_insertion_operations() -> [int, dict[str, str]]:
  print_line()
  print(Fore.LIGHTMAGENTA_EX)
  print("Finally, would you like to:")
  print("1. Insert an entity")
  print("2. Insert a relationship")
  print(Style.RESET_ALL)
  
  inp = -1
  while True:
    inp = (input("Enter 1 or 2 to represent your choice: "))
    try:
      inp = int(inp)
    except ValueError:
      print(Fore.RED + "Enter a valid number")
      print(Style.RESET_ALL)
      continue
    
    if(inp not in (1, 2)):
      print(Fore.RED + "Invalid choice, please try again")
      print(Style.RESET_ALL)
    else:
      print_line()
      break
    
  if inp == 1:
    return prompt_insertion_entities()
  else:
    return prompt_insertion_relationships()
  
def prompt_insertion_entities() -> [int, dict[str, str]]:
  print_line()
  print(Fore.LIGHTMAGENTA_EX)
  print("Select one of the following queries: ")
  print("1. Insert a new Country")
  print("2. Insert a new Ingredient")
  print("3. Insert a new Organisation")
  print(Style.RESET_ALL)
  
  args = {}
  command_num = -1
  while True:
    inp = (input("Enter 1, 2 or 3 to represent your choice: "))
    try:
      inp = int(inp)
    except ValueError:
      print(Fore.RED + "Enter a valid number")
      print(Style.RESET_ALL)
      continue
    if inp == 1:
      Country_name = str(input("Enter the country name: "))
      args["Country_name"] = Country_name
      Ingredient_produced = str(input("Enter the ingredient produced: "))
      args["Ingredient_produced"] = Ingredient_produced
      Cuisine_name = str(input("Enter the Cuisine name: "))
      args["Cuisine_name"] = Cuisine_name
      Colonized_country_name = str(input("Enter the colonized country name: "))
      args["Colonized_country_name"] = Colonized_country_name
      Soil_type = str(input("Enter the soil type of the country: "))
      args["Soil_type"] = Soil_type
      Climate = str(input("Enter the climate of the country: "))
      args["Climate"] = Climate
      command_num = 25
      break
    elif inp == 2:
      Ingredient_name = str(input("Enter the ingredient name: "))
      args["Ingredient_name"] = Ingredient_name
      Ingredient_type = str(input("Enter the ingredient type: "))
      args["Ingredient_type"] = Ingredient_type
      Soil_required = str(input("Enter the soil required: "))
      args["Soil_required"] = Soil_required
      command_num = 26
      break
    elif inp == 3:
      Organisation_name = str(input("Enter the name of the organisation: "))
      args["Organisation_name"] = Organisation_name
      ceo_fname = str(input("Enter the first name of the CEO: "))
      args["ceo_fname"] = ceo_fname
      ceo_lname = str(input("Enter the last name of the CEO: "))
      args["ceo_lname"] = ceo_lname
      while True:
        year_of_origin = (input("Enter the year of origin of the organisation: "))
        try:
          year_of_origin = int(year_of_origin)
        except ValueError:
          print(Fore.RED + "Enter a valid number")
          print(Style.RESET_ALL)
          continue
        break        
      args["year_of_origin"] = year_of_origin
      oversees_country = str(input("Enter the country the organisation oversees: "))
      args["oversees_country"] = oversees_country
      command_num = 27
      break
    else:
      print(Fore.RED + "Invalid input, try again")
      print(Style.RESET_ALL)
  
  print_line()
  return [command_num, args]

def prompt_insertion_relationships() -> [int, dict[str, str]]:
  print_line()
  print(Fore.LIGHTMAGENTA_EX)
  print("Select one of the following queries: ")
  print("1. Insert a processed using Technique Relationship")
  print("2. Insert a Specializes relationship")
  print("3. Insert a Manufactures relationship")
  print(Style.RESET_ALL)
  
  args = {}
  command_num = -1
  while True:
    inp = (input("Enter 1, 2 or 3 to represent your choice: "))
    try:
      inp = int(inp)
    except ValueError:
      print(Fore.RED + "Enter a valid number")
      print(Style.RESET_ALL)
      continue
    
    if inp == 1:
      Technique_name = str(input("Enter the technique name: "))
      args["Technique_name"] = Technique_name
      Source_ingredient_name = str(input("Enter the ingredient sourced in the processed relation: "))
      args["Source_ingredient_name"] = Source_ingredient_name
      Product_ingredient_name = str(input("Enter the ingredient produced in the processed relation: "))
      args["Product_ingredient_name"] = Product_ingredient_name
      command_num = 28
      break
    elif inp == 2:
      Chef_fname = str(input("Enter the first name of the chef: "))
      args["Chef_fname"] = Chef_fname
      Chef_lname = str(input("Enter the last name of the chef: "))
      args["Chef_lname"] = Chef_lname
      Specialised_cuisine = str(input(f"Enter {Chef_fname}'s specialised cuisine: "))
      args["Specialised_cuisine"] = Specialised_cuisine
      command_num = 29
      break
    elif inp == 3:
      Brand_name = str(input("Enter the brand name: "))
      args["Brand_name"] = Brand_name
      Food_Item_manufactured = str(input("Enter the food item manufactured: "))
      args["Food_Item_manufactured"] = Food_Item_manufactured
      command_num = 30
      break
    else:
      print(Fore.RED + "Invalid input, try again")
      print(Style.RESET_ALL)
      
  print_line()
  return [command_num, args]

def prompt_updation_operations() -> [int, dict[str, str]]:
  print_line()
  print(Fore.LIGHTMAGENTA_EX)
  print("Select one of the following queries: ")
  print("1. Update the Climate of a Country X, to some new climate Y")
  print("2. Update the number of Michelin Stars of a Famous Restaurant X, to some new value N")
  print("3. Update the Owner of a Famous Restaurant X, to some new owner Y")
  print(Style.RESET_ALL)
  
  args = {}
  command_num = -1
  while True:
    inp = (input("Enter 1, 2 or 3 to represent your choice: "))
    try:
      inp = int(inp)
    except ValueError:
      print(Fore.RED + "Enter a valid number")
      print(Style.RESET_ALL)
      continue
    
    if inp == 1:
      new_climate = str(input("Enter the new climate, Y: "))
      args["new_climate"] = new_climate
      country_name = str(input("Enter the name of the country, X: "))
      args["country_name"] = country_name
      old_climate = str(input("Enter the old climate: "))
      args["old_climate"] = old_climate
      command_num = 22
      break
    elif inp == 2:
      while True:
        new_michelin_stars = (input("Enter the new number of michelin stars, N: "))
        try:
          new_michelin_stars = int(new_michelin_stars)
        except ValueError:
          print(Fore.RED + "Enter an int")
          print(Style.RESET_ALL)
          continue
        break
      args["new_michelin_stars"] = new_michelin_stars
      name = str(input("Enter the name of the resturant, X: "))
      args["name"] = name
      street = str(input(f"Enter the street of restaurant {name}: "))
      args["street"] = street
      city = str(input(f"Enter the city of the restaurant {name}: "))
      args["city"] = city
      state = str(input(f"Enter the state of the restaurant {name}: "))
      args["state"] = state
      country = str(input(f"Enter the country of the restaurant {name}: "))
      args["country"] = country
      command_num = 23
      break
    elif inp == 3:
      new_owner_fname = str(input("Enter the new owner's first name: "))
      args["new_owner_fname"] = new_owner_fname
      new_owner_lname = str(input("Enter the new owner's last name: "))
      args["new_owner_lname"] = new_owner_lname
      name = str(input("Enter the name of the resturant, X: "))
      args["name"] = name
      street = str(input(f"Enter the street of restaurant {name}: "))
      args["street"] = street
      city = str(input(f"Enter the city of the restaurant {name}: "))
      args["city"] = city
      state = str(input(f"Enter the state of the restaurant {name}: "))
      args["state"] = state
      country = str(input(f"Enter the country of the restaurant {name}: "))
      args["country"] = country
      command_num = 24
      break
    else:
      print(Fore.RED + "Invalid input, try again")
      print(Style.RESET_ALL)
  print_line()
  
  return [command_num, args]

def prompt_deletion_operations() -> [int, dict[str, str]]:
  print_line()
  print(Fore.LIGHTMAGENTA_EX)
  print("Finally, would you like to:")
  print("1. Delete an entity")
  print("2. Delete a relationship")
  print(Style.RESET_ALL)
  
  inp = -1
  while True:
    inp = (input("Enter 1 or 2 to represent your choice: "))
    try:
      inp = int(inp)
    except ValueError:
      print(Fore.RED + "Enter a valid number")
      print(Style.RESET_ALL)
      continue
    
    if(inp not in (1, 2)):
      print(Fore.RED + "Invalid choice, please try again")
      print(Style.RESET_ALL)
    else:
      print_line()
      break
    
  if inp == 1:
    return prompt_delete_entities()
  else:
    return prompt_delete_relationships()
  
def prompt_delete_entities() -> [int, dict[str, str]]:
  print_line()
  print(Fore.LIGHTMAGENTA_EX)
  print("Select one of the following queries: ")
  print("1. Delete a country X")
  print("2. Delete a Brand X")
  print("3. Delete a Famous Chef X")
  print(Style.RESET_ALL)
  
  args = {}
  command_num = -1
  while True:
    inp = (input("Enter 1, 2 or 3 to represent your choice: "))
    try:
      inp = int(inp)
    except ValueError:
      print(Fore.RED + "Enter a valid number")
      print(Style.RESET_ALL)
      continue
    
    if inp == 1:
      country = str(input("Enter the country, X: "))
      args["country"] = country
      command_num = 16
      break
    elif inp == 2:
      brand = str(input("Enter the brand, X: "))
      args["brand"] = brand
      command_num = 17
      break
    elif inp == 3:
      first_name = str(input("Enter the first name of the famous chef, X: "))
      args["first_name"] = first_name
      last_name = str(input("Enter the last name of the famous chef, X: "))
      args["last_name"] = last_name
      command_num = 18
      break
    else:
      print(Fore.RED + "Invalid input, try again")  
      print(Style.RESET_ALL)
  print_line()
  
  return [command_num, args]

def prompt_delete_relationships() -> [int, dict[str, str]]:
  print_line()
  print(Fore.LIGHTMAGENTA_EX)
  print("Select one of the following queries: ")
  print("1. Delete a Produces relationship between a Country X and an Ingredient Y")
  print("2. Delete a Serves relationship between a Famous Restaurant X and a Cuisine Y")
  print("3. Delete a Manufactures relationship between a Brand X and a Food Item Y")
  print(Style.RESET_ALL)
  
  args = {}
  command_num = -1
  while True:
    inp = (input("Enter 1, 2 or 3 to represent your choice: "))
    try:
      inp = int(inp)
    except:
      print(Fore.RED + "Enter a valid number")
      print(Style.RESET_ALL)
      continue
    
    if inp == 1:
      country = str(input("Enter the country, X: "))
      args["country"] = country
      ingredient = str(input("Enter the ingredient, Y: "))
      args["ingredient"] = ingredient
      command_num = 19
      break
    elif inp == 2:
      branch = str(input("Enter the Famous Restaurant X: "))
      args["branch"] = branch
      street = str(input(f"Enter the street of restaurant {branch}: "))
      args["street"] = street
      city = str(input(f"Enter the city of the restaurant {branch}: "))
      args["city"] = city
      state = str(input(f"Enter the state of the restaurant {branch}: "))
      args["state"] = state
      country = str(input(f"Enter the country of the restaurant {branch}: "))
      args["country"] = country
      cuisine = str(input("Enter the cuisine, Y: "))
      args["cuisine"] = cuisine
      command_num = 20
      break
    elif inp == 3:
      brand = str(input("Enter the brand, X: "))
      args["brand"] = brand
      food_item = str(input("Enter the food item, Y: "))
      args["food_item"] = food_item
      command_num = 21
      break
    else:
      print(Fore.RED + "Invalid input, try again")
      print(Style.RESET_ALL)
  
  print_line()
    
  return [command_num, args]
  
  
####################################################################  

from os import system
from termtables import print as print_table
  
if __name__ == "__main__":
  get_meta()
  print(Fore.MAGENTA)
  print("Welcome to our food database!")
  print("Note: enter 'NULL' for NULL values throughout")
  print(Style.RESET_ALL)
  while True:
    command_num, arguments = prompt_categories()
    # system('clear')
    if command_num < 0:
      print("Thank you for using our database!")
      break
    else:
      status_code, results = execute_command(command_num, arguments)
      color = Fore.GREEN if status_code == 0 else Fore.RED
      print(color + f"Status Code: {status_code}, {'(SUCCESS)' if status_code == 0 else '(FAIL)'}")
      print(Style.RESET_ALL)
      
      if (len(results) > 0):
        headers = [col for col in results[0]]
        table = [[None for _ in range(len(headers))] for _ in range(len(results))]
        
        col_index = 0
        for col in headers:
          row_index = 0
          for tuple in results:
            table[row_index][col_index] = results[row_index][col]
            row_index += 1
          col_index += 1
        print_table(table, header=headers)
      else:
        print("No tuples returned\n")
          
      input(Back.CYAN + "Press 'enter' to continue")
      print(Style.RESET_ALL)
      system('clear')  
      