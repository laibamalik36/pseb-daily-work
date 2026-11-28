# ============= Service Order System =============
a = "=" * 30
project_name = "Service Order System"
print(f" {project_name:^50} ")

def display_services():
    print("Available Services with charges:")
    print("1. AC Service 1000. Additional Hours: Rs 800 per hour")
    print("2. Carpenter 1200. Additional Hours: Rs 800 per hour")
    print("3. Electrician 1500. Additional Hours: Rs 900 per hour")

def calculate_cost(choice, hours):
    if choice == 1:
        base_cost = 1000
        additional_cost = 800 * (hours - 1) if hours > 1 else 0
    elif choice == 2:
        base_cost = 1200
        additional_cost = 800 * (hours - 1) if hours > 1 else 0
    elif choice == 3:
        base_cost = 1500
        additional_cost = 900 * (hours - 1) if hours > 1 else 0
    else:
        print("Invalid service choice. Please select a valid option.")
        return None

    total_cost = base_cost + additional_cost
    return total_cost

def display_order(name, area, phone, total_cost):
    print(a*2)
    print(f"Thank You for your order, {name}!")
    print(f"Our representative will arrive to {area}")
    print(f"Your Contact no is: {phone}")
    print(f"Your Total Bill payable is: {total_cost}")
    print(a*2)


def get_phone_number():
    while True:
        phone = input("Enter your phone number: ")
        phone = phone.strip()
        phone = phone.replace(" ", "").replace("-", "")
        if len(phone) == 11 and phone.isdigit():
            return phone
        else:
            print("Invalid phone number. Please enter a 11-digit number.")

name = input("Enter your name: ")
area = input("Enter the area of the house: ")
hours = int(input("Enter the number of hours required for the service: "))
# phone = input("Enter your phone number: ")
phone = get_phone_number()

display_services()
choice = int(input("Enter your choice (1-3): "))
display_order(name, area, phone, calculate_cost(choice, hours))