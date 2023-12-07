# Foody-Hub Food Database

## Introduction 
Welcome to our mini-world revolving around food and types of food. In this project
we dive into exploring the relationships, attributes, and connections that define the
food industry. This mini world is a culinary database, organized to enable information
retrieval and analysis. It includes entities like Ingredients, Countries, Famous Restau-
rants, Food Items, Brands, Organizations, Famous Chefs, Techniques, and Cuisines,
each offering a unique method to go through the food world.

## Users of the Database
- **Foodie people:** People looking for new things to eat everyday may find the database very handy.
- **Food Allergic people:** People with food allergies can check the ingredients list from the database.
- **Chefs and Cooks:** Professional and home cooks could use the database to search for ingredient information.
- **Nutritionists and Dieticians:** These professionals may use the database toprovide dietary recommendations, track nutrient intake, and assess the nutritional value of different food items.
- **Bloggers:** They can use the database to gather more information about the
item they are reviewing.
- **Scientists and Researchers:** Scientists and Researchers may use the database to gather data for food-related studies, in topics related to nutrition and culinary trends.

## Applications/Purpose of the Database
- **Food Allergen information:** Individuals with food allergies or sensitivities can access the database to check ingredient lists and allergen information to make safe food choices.
- **Third party apps:** Food delivery and restaurant apps can use the database to create their menus and include more new items. They can also use the database to let the users filter food by restaurant, cuisine, ingredients, etc.
- **Personalised Health and Dietary Plans:** Healthcare providers can use the database for information to create personalized health and diet plans for individuals, considering their specific nutritional needs and goals, since our database contains info on the major nutrients found in each food item.

## Database Snapshot
![Database Snapshot](/Relational.png)

## How to start?
To start using our database run our program by following the given steps after cloning the repository:
```bash
cd source_code
python main.py
```

## Functionalities Implemented:
### A) RETRIEVAL QUERIES:
#### 1. Aggregate Queries:
1) **List** the `Names` and `Time_taken_minutes` of the `Techniques` used to prepare the `Food_item` _X_, which take the **shortest** and **longest** times.
2) **List** the **number** of `Food_items` produced by `Brand` _X_.
3) **List** the **average** `Time_taken` to produce any `Food_item` served by the `Famous_Restaurant` _X_.
#### 2. Search Queries:
1) **List** the `Names` of all `Ingredients` which have _X_ as **major** `Nutrients`.
2) **List** the `Cuisines` served by those `Famous_Restaurants` whose `Head_Chef’s First_Name` contains the **substring** _'X'_.
3) **List** the `Names` of the `Food_Items` in whose `Preparation` the `Equipments_Used` in the `Techniques` used have the **substring** _'X'_ in them and whose `Cuisines` contain the **substring** _Y_ in their `Names`.
#### 3. Selection Queries:
1) **List** the **details** of all `Ingredients` that provide the Major `Nutrient` _X_.
2) **List** the **details** of all `Famous_Restaurants` which were **established** in the **decade** _X_ (`Years` _X_ to _X+9_).
3) **List** the **details** of all `Famous_Chefs` **born** in the `Country` _X_.
#### 4. Projection Queries:
1) **List** the `Names` of all `Ingredients` that can grow in the `Cropping_Season` _X_.
2) **List** the `Names` and `Michelin_Stars` of all `Famous_Restaurants` started in the `Year` _N_.
3) **List** the `Names` of all `Techniques` that use the `Equipment` _X_.
### B) ANALYSIS QUERIES:
1) **List** the Major `Nutrients` provided by the `Ingredients` of `Food_Item` _X_.
2) **List** the Major `Nutrients` of all `Food_Items` which are `Veg`.
3) **List** the `Names` of the `Food_Items` along with their respective `Famous_Restaurants` served by `Famous_Restaurants` with at least _N_ `Michelin_Stars`.
### C) MODIFICATION QUERIES:
#### 1. Deletion Queries:
1) **Entities:**
    1) **Delete** a `Country` _X_ if it **no longer exists**.
    2) **Delete** a `Brand` _X_ if it **no longer Manufactures** any `Food Items`.
    3) **Delete** a `Famous_Chef` _X_ if they **die**.
2) **Relationships:**
    1) **Delete** a `Production` relationship if a `Country` _X_ **no longer produces** some `Ingredient` _Y_.
    2) **Delete** a `Serves` relationship if a `Famous_Restaurant` _X_ **no longer serves** some `Cuisine` _Y_.
    3) **Delete** a `Manufactures` relationship if a `Brand` _X_ **stops producing** a `Food_Item` _Y_. 
#### 2. Updation Queries:
1) **Update** the `Climate` of a `Country` _X_ that may have changed (due to say climate change).
2) **Update** the `Michelin_Stars` of a `Famous_Restaurant` _X_ if their count changes. 
3) **Update** the `Owner` of a `Famous_Restaurant` _X_ if they change.
#### 3. Insertion Queries:
1) **Entities:**
    1) **Insert** a new `Country` _X_ with all its values (All that are applicable).
    2) **Insert** a new `Ingredient` _X_ with all its values (All that are applicable).
    3) **Insert** a new `Organisation` _X_ with all its values (All that are applicable).
2) **Relationships:**
    1) **Insert** a `Processed using` relationship, which relates two **existing** `Ingredients` and an **existing** `Technique`.
    2) **Insert** a `Specializes` relationship if an **existing** `Famous_Chef` adds a new `Cuisine` to their skills.
    3) **Insert** a Manufactures relationship if a Brand starts producing some `Food_Item`.


## Authors 
- [Kritin Madireddy](https://github.com/How2Kritin)
- [Varun Edachalli](https://github.com/Varun0157)
- [Ashutosh Rudrabhatla](https://github.com/ashurudra09)
- [Samyak Mishra](https://github.com/someyuck)
- [Priet Ukani](https://github.com/priet-ukani)

