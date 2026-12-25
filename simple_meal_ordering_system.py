class Meal:
    def __init__(self, main_dish, side_dish, drink, dessert):
        self.main_dish = main_dish
        self.side_dish = side_dish
        self.drink = drink
        self.dessert = dessert

    def showOrder(self):
        print("Main Dish:", self.main_dish)
        print("Side Dish:", self.side_dish)
        print("Drink:", self.drink)
        print("Dessert:", self.dessert)


class MealBuilder:
    def __init__(self):
        self.meal = Meal(None, None, None, None)

    def add_main_dish(self, main_dish):
        self.meal.main_dish = main_dish

    def add_side_dish(self, side_dish):
        self.meal.side_dish = side_dish

    def add_drink(self, drink):
        self.meal.drink = drink

    def add_dessert(self, dessert):
        self.meal.dessert = dessert

    def build(self):
        return self.meal


def take_order(customer_number):
    print(f"\nCustomer {customer_number}, please place your order:")
    builder = MealBuilder()

    builder.add_main_dish(input("Enter your main dish: "))
    builder.add_side_dish(input("Enter your side dish: "))
    builder.add_drink(input("Enter your drink: "))
    builder.add_dessert(input("Enter your dessert: "))

    return builder.build()


for customer_number in range(1, 3):
    meal = take_order(customer_number)
    print(f"\nCompleted order for customer {customer_number}:")
    meal.showOrder()