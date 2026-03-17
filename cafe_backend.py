import uuid
import datetime
from db_config import get_connection


def save_to_db(order_id, name, phone, item, price):
    conn = get_connection()
    if conn:
        try:
            cursor = conn.cursor()
            query = "INSERT INTO orders (order_id, customer_name, phone, item, total) VALUES (%s, %s, %s, %s, %s)"
            values = (order_id, name, phone, item, price)
            cursor.execute(query, values)
            conn.commit()
            print("✔ Order logged to database successfully.")
        except Exception as e:
            print(f"❌ Failed to save order: {e}")
        finally:
            conn.close()


def generate_order_id():
    return str(uuid.uuid4())[:8].upper()


def menu():
    cafe_items = {
        "Espresso": 3.00, "Americano": 3.50, "Latte": 4.50,
        "Cappuccino": 4.50, "Mocha": 5.00, "Cold Brew": 4.75,
        "Earl Grey Tea": 3.00, "Matcha Latte": 5.00,
        "Croissant": 3.50, "Avocado Toast": 8.00
    }
    print("\n--- THE DAILY GRIND CAFE MENU ---")
    for item, price in cafe_items.items():
        print(f"{item:20} - ${price:.2f}")
    print("---------------------------------\n")
    return cafe_items


def process_order(user_choice, menu_dict, name, phone):
    # Clean the input to match dictionary keys
    item_lookup = user_choice.strip().title()

    if item_lookup in menu_dict:
        order_id = generate_order_id()
        price = menu_dict[item_lookup]
        time_now = datetime.datetime.now().strftime("%H:%M")

        # 1. Print Receipt
        print(f"\n" + "="*30)
        print(f"RECEIPT - ID: #{order_id}")
        print(f"Customer: {name}")
        print(f"Time: {time_now}")
        print(f"-"*30)
        print(f"Item: {item_lookup}")
        print(f"Total: ${price:.2f}")
        print(f"="*30)

        # 2. Save to DB
        save_to_db(order_id, name, phone, item_lookup, price)
    else:
        print(f"\nSorry, we don't have '{user_choice}' on the menu.")


def order_flow():
    print("Welcome to The Daily Grind!")
    name = input("May I know your name, please? ").strip()
    number = input("Enter your phone number to proceed: ").strip()

    if not number.isdigit():
        print("Invalid number. Please use digits only.")
        return

    current_menu = menu()
    user_choice = input("What would you like to order today? ")

    # We pass 'number' here so it can be saved to the DB
    process_order(user_choice, current_menu, name, number)


# if __name__ == "__main__":
    # order_flow()
