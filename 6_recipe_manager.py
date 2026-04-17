'''
Program: recipe_manager.py
Course: FODS
Assignment: 3
Description: Creates Dish and Cookbook classes to manage a collection of dishes with attributes dish_id, dish_name, ingredients, and instructions.
'''

class Dish:
    def __init__(self, dish_id, dish_name, ingredients, instructions):
        self.dish_id      = dish_id
        self.dish_name    = dish_name
        self.ingredients  = ingredients
        self.instructions = instructions

    def show(self):
        print(f"\n  ID          : {self.dish_id}")
        print(f"  Name        : {self.dish_name}")
        print(f"  Ingredients : {', '.join(self.ingredients)}")
        print(f"  Instructions: {self.instructions}")


class Cookbook:
    def __init__(self):
        self.recipes = []

    def add_recipe(self, dish):
        self.recipes.append(dish)
        print(f"'{dish.dish_name}' added to cookbook.")

    def show_all(self):
        if not self.recipes:
            print("No dishes in the cookbook yet.")
            return
        print("\n" + "=" * 50)
        print("       All Dishes in Cookbook")
        print("=" * 50)
        for dish in self.recipes:
            dish.show()
        print("=" * 50)

    def find_dish(self, name):
        for dish in self.recipes:
            if dish.dish_name.lower() == name.lower():
                dish.show()
                return
        print(f"'{name}' was not found in the cookbook.")


book = Cookbook()

total = int(input("How many dishes would you like to add? "))
for i in range(total):
    print(f"\n--- Dish {i + 1} ---")
    d_id   = input("Dish ID: ")
    d_name = input("Dish Name: ")
    ingr   = input("Ingredients (comma-separated): ").split(',')
    instr  = input("Instructions: ")
    book.add_recipe(Dish(d_id, d_name, ingr, instr))

book.show_all()

query = input("\nEnter a dish name to search: ")
book.find_dish(query)
