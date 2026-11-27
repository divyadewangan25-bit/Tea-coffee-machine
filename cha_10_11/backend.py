
import json

from ingredients import Ingredients

class  Tea_Coffee_Maker:

    def __init__(self):

        Ingredient_data = Ingredients()
        self.ingredients = Ingredient_data.ingredients
      

        self.tea = {
            "normal_tea": {
                "num": 1,
                "water": 100,
                "tea_powder": 10,
                "milk": 50,
                "sugar": 10,
                "price": 20
            },

            "masala_tea": {
                "num": 2,
                "water": 100,
                "milk": 50,
                "tea_powder": 10,
                "sugar": 10,
                "masala": 5,
                "price": 30
            },

            "ginger_tea": {
                "num": 3,
                "water": 100,
                "milk": 100,
                "tea_powder": 10,
                "sugar":10,
                "ginger":5,
                "price": 40
            }
        }

        self.coffee = {
            "normal_coffee": {
                "num": 1,
                "water": 100,
                "milk": 100,
                "coffee_powder": 10,
                "sugar": 10,
                "price": 30
            },

            "cold_coffee": {
                "num": 2,
                "water": 100,
                "coffee_powder": 10,
                "sugar": 15,
                "ice": 50,
                "milk": 50,
                "price": 40
                
            },

            "cappuccino": {
                "num": 3,
                "milk": 120,
                "coffee_powder": 10,
                "sugar": 10,
                "milk_foam": 30,
                "price": 50
            }
        }

        self.money = 0
        self.total_drinks = 0

        self.load_data()

    def show_main_menu(self):

        print("\n  ~~~~~~~~~~~ MAIN MENU ~~~~~~~~~~~")

        print("1. Tea")
        print("2. Coffee")
        print("3. Report")
        print("4. Refill")
        print("5. Exit")

    def show_drink_menu(self, drink_type):

        print("\n---------DRINK MENU-----------")

        if drink_type == "tea":

            for tea, details in self.tea.items():
                print(str(details["num"]), tea.title(), "₹" + str(details["price"]) )

        elif drink_type == "coffee":

            for coffee , details in self.coffee.items():
                print(str(details["num"]), coffee.title(), "₹" + str(details["price"]))

        # else:
        #     print("Invalid choice , choose correct one 2 :) ")


    def check_ingredients(self, drink_type, drink_name):

        if drink_type == "tea":
            drink = self.tea[drink_name]

        elif drink_type == "coffee":
            drink = self.coffee[drink_name]

        for ingredient, required_amount in drink.items():

            if ingredient == "price" or ingredient == "num":
                continue

            if self.ingredients[ingredient] < required_amount:
                print("Sorry! Not enough ", ingredient )

                return False

        return True 

    def take_payment(self , price):

        print("\nPrice:", "₹" + str(price))

        total_payment =  0

        while total_payment < price:
            remaining = price - total_payment
            print("You need to pay ₹" + str(remaining))

            try:
                payment = int(input("Enter amount: ₹"))

                if payment <= 0:
                    print("Please enter a valid amount.")
                else:
                    total_payment += payment

            except ValueError:
                print("Please enter numbers only.")


        if total_payment > price :
            change = total_payment - price
            print("Here is your change: ₹" + str(change))

        else:
            print("Payment received successfully.")

        self.money += price


    
    def make_drink(self, drink_type, drink_name):

        if drink_type == "tea":
            drink = self.tea[drink_name]

        elif drink_type == "coffee":
            drink = self.coffee[drink_name]

        for ingredient , required_amount in drink.items():

            if ingredient == "price" or ingredient == "num":
                continue

            else:
                self.ingredients[ingredient] -= required_amount

        print("\nYour", drink_name.title(), "is ready!")

        self.total_drinks += 1


    def save_data(self):

        data = {
            "money": self.money,
            "total_drinks": self.total_drinks,
            "ingredients": self.ingredients
        }

        with open("cha_10_11/machine_data.json", "w") as file:
            json.dump(data, file, indent=4)

    def load_data(self):

        try:
            with open("cha_10_11/machine_data.json", "r") as file:
                data = json.load(file)

                self.money = data["money"]
                self.total_drinks = data["total_drinks"]
                self.ingredients = data["ingredients"]

        except FileNotFoundError:
            print("No previous data found, Starting a new machine.")


    def report(self):

        print("\n========= REPORT ===========")

        print("Total money: ₹"+ str(self.money))
        print("Total Drink sold:", self.total_drinks)
        
        print("\nRemaining ingredients: ")

        for ingredient , amount in self.ingredients.items():

            print(ingredient.title(), ":", amount)
        print("*******************************")


    def refill(self):

        print("\n--------- REFILL MACHINE ----------")

        for ingredient in self.ingredients:
            amount = int(input("Add amount of " + ingredient + ":"))

            self.ingredients[ingredient] += amount

        print("Machine refilled successfully!")



    def start(self):

        print("======================================")
        print("   WELCOME TO THE TEA & COFFEE MAKER  ")
        print("======================================")


        while True:

            print("\n* What would you like to do?")

            self.show_main_menu()

            choice = input("Enter your choise: ").lower()

            if choice == "1":
                self.show_drink_menu("tea")

                
                drink_name = input("Which tea do you want? ").lower().strip()
                drink_name = drink_name.replace(" ", "_")

                for tea, item in self.tea.items():
                    if str(item["num"]) == drink_name or tea.title() == drink_name:
                        drink_name = tea

                if drink_name not in self.tea:
                    print("Sorry! This tea is not available.")
                    continue

                if not self.check_ingredients("tea", drink_name):
                    print("Please select another drink.")
                    continue

                price = self.tea[drink_name]["price"]

                self.take_payment(price)

                self.make_drink("tea", drink_name)
                self.save_data()


            elif choice == "2":

                self.show_drink_menu("coffee")

                drink_name = input("Which coffee do you want? ").lower().strip()
                drink_name = drink_name.replace(" ", "_")

                for coffee, item in self.coffee.items():
                    if str(item["num"]) == drink_name or coffee.title() == drink_name:
                        drink_name = coffee
                

                
                if drink_name not in self.coffee:

                    print("Sorry! This coffee is not available.")

                    continue

                if not self.check_ingredients("coffee", drink_name):

                    print("Please select another drink.")

                    continue

                price = self.coffee[drink_name]["price"]

                self.take_payment(price)

                self.make_drink("coffee", drink_name)
                self.save_data()

            elif choice == "3":

                self.report()

            elif choice == "4":

                self.refill()
                self.save_data()

            elif choice == "5" or choice == "exit":

                # self.save_data()

                print("\nThank you for using Tea & Coffee Maker!")

                break

            else:

                print("Invalid choice. Please try again.")




























       

   