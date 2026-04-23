# The beginning of the class
# Define the Class to manage the shoe
# Define contructor and initiatlize the different attributes
class Shoe:
    def __init__(self, country, code, product, cost, quantity):
        self.country = country
        self.code = code
        self.product = product
        self.cost = float(cost)
        self.quantity = int(quantity)
        # Quantity of shoes is a whole number
        # We initialise as a float
        # Cause cost is a currency that has decimal places.

    # We define method for cost & quantity because they are math variables
    # Math variables are values that may be subject to change, hence a method.
    # Not necessary for the normal text labels (i.e. country. code & product)

    # Add the code to return the cost of the shoes.
    def get_cost(self):
        return self.cost

    # Add the code to return the quantity of the shoes.
    def get_quantity(self):
        return self.quantity

    # Add a code to returns a string representation of a class.
    def __str__(self):
        return (
            f"{self.country}, {self.code}, {self.product},"
            f"{self.cost}, {self.quantity}"
        )


# =============Shoe list===========
# The list will be used to store a list of objects of shoes.
# String values must be in quotes.
shoe_list = []

# ==========Functions outside the class==============
"""
This function will open the file inventory.txt
and read the data from this file,
then create a shoes object with this data
and append this object into the shoes list. One line in this file represents
data to create one object of shoes. You must use the try-except
 in this function for error handling. Remember
  to skip the first line using your code.
"""


def read_shoes_data():
    # Defensive programming
    try:
        with open("inventory.txt", "r") as inventory_file:
            next(inventory_file)  # Skips first line (header)

            for line in inventory_file:
                shoe_details = line.strip().split(",")

                # This code checks if we have all 5 pieces of data
                # before creating the object
                if len(shoe_details) == 5:
                    temp_shoe = Shoe(
                        shoe_details[0],
                        shoe_details[1],
                        shoe_details[2],
                        shoe_details[3],
                        shoe_details[4],
                    )
                    shoe_list.append(temp_shoe)

        print("Inventory data has been loaded successfully.")

    except FileNotFoundError:
        print("Error: The file 'inventory.txt' was not found.")
    except Exception as error:
        print(f"An unexpected error occurred: {error}")


def capture_shoes():
    """
    This function will allow a user to capture data
    about a shoe and use this data to create a shoe object
    and append this object inside the shoe list.
    """

    # Input from the Nike Manager
    country = input("Enter the country: ")
    code = input("Enter the SKU code: ")
    product = input("Enter the product name: ")

    try:
        cost = float(input("Enter the cost: "))
        quantity = int(input("Enter the quantity: "))

        # Create the new object and add it to our list
        new_shoe = Shoe(country, code, product, cost, quantity)
        shoe_list.append(new_shoe)
        print(f"\n{product} has been added to the inventory.")

    except ValueError:
        print("\nError: Please enter a number for cost and quantity.")


def view_all():
    """
    This function will iterate over the shoes list and
    pnt the details of the shoes returned from the __str__
    function. Optional: you can organise your data in a table format
    by using Python’s tabulate module.
    """

    if not shoe_list:
        print("The inventory is currently empty.")
    else:
        for shoe in shoe_list:
            print(shoe)


def re_stock():
    # Lowest item, ultimately needing restock
    """
    This function will find the shoe object with the lowest quantity,
    which is the shoes that need to be re-stocked. Ask the user if they
    want to add this quantity of shoes and then update it.
    This quantity should be updated on the file for this shoe.
    """
    if not shoe_list:
        print("Inventory is empty.")
        return

    # Find the shoe with the lowest quantity
    # We assume the first shoe is the lowest, then compare the rest
    lowest_shoe = shoe_list[0]
    for shoe in shoe_list:
        if shoe.get_quantity() < lowest_shoe.get_quantity():
            lowest_shoe = shoe

    print(
        f"\nThe shoe with the lowest stock is: {lowest_shoe.product}"
        f"({lowest_shoe.quantity} units)"
    )

    try:
        choice = input("Do you want to add stock? (yes/no): ").lower()
        if choice == "yes":
            extra_qty = int(input("How many units would you like to add?: "))
            # Update the object's quantity
            lowest_shoe.quantity += extra_qty

            # Write the updated shoe_list back to inventory.txt
            with open("inventory.txt", "w") as f:
                f.write("Country,Code,Product,Cost,Quantity\n")  # Header
                for s in shoe_list:
                    # We write the attributes in the same order as the file
                    f.write(f"{s.country},{s.code},{s.product},{s.cost},{s.quantity}\n")

            print("Stock updated and saved to file successfully!")

    except ValueError:
        print("Invalid input. Quantity must be a whole number.")


def search_shoe():
    """
    This function will search for a shoe from the list
    using the shoe code and return this object so that it will be printed.
    """

    search_code = input("Enter the shoe code to search for: ")
    for shoe in shoe_list:
        if shoe.code == search_code:
            print("\n--- Shoe Found ---")
            print(shoe)
            return shoe  # Return the object as requested

    print("Sorry, that shoe code was not found.")
    return None


def value_per_item():
    """
    This function will calculate the total value for each item.
    Please keep the formula for value in mind: value = cost * quantity.
    Print this information on the console for all the shoes.
    """

    print("\n--- Total Value per Product ---")
    for shoe in shoe_list:
        # Use our getter methods to do the math safely
        total_value = shoe.get_cost() * shoe.get_quantity()
        print(f"{shoe.product}: Total Value = R{total_value:,.2f}")


def highest_qty():
    """
    Write code to determine the product with the highest quantity and
    print this shoe as being for sale.
    """
    if not shoe_list:
        print("No stock available.")
        return

    # "King of the Hill" logic for the highest quantity
    highest_shoe = shoe_list[0]
    for shoe in shoe_list:
        if shoe.get_quantity() > highest_shoe.get_quantity():
            highest_shoe = shoe

    print(
        f"\n SALE: {highest_shoe.product} is now on clearance! "
        f" (High Stock: {highest_shoe.quantity})"
    )


# ==========Main Menu=============
"""
Create a menu that executes each function above.
This menu should be inside the while loop. Be creative!
"""

# This is usually the very last part of your script

while True:
    print("\n" + "_" * 30)
    print("✔ NIKE WAREHOUSE SYSTEM ✔")
    print("=" * 30)
    print("1. Load Inventory Data from File")
    print("2. View All Shoes")
    print("3. Add New Shoe (Manual Capture)")
    print("4. Re-stock Lowest Quantity Item")
    print("5. Search for a Shoe (by Code)")
    print("6. View Total Stock Value per Item")
    print("7. View Highest Stock (Clearance Sale)")
    print("8. Exit System")
    print("_" * 30)

    choice = input("Enter your selection (1-8): ")

    if choice == "1":
        read_shoes_data()

    elif choice == "2":
        view_all()

    elif choice == "3":
        capture_shoes()

    elif choice == "4":
        re_stock()

    elif choice == "5":
        search_shoe()

    elif choice == "6":
        value_per_item()

    elif choice == "7":
        highest_qty()

    elif choice == "8":
        print("\nThank you for using the Nike Warehouse System. Goodbye!")
        break  # This is what stops the while loop

    else:
        print(
            "\nOops! That wasn't a valid option." " Please enter a number from 1 to 8."
        )
