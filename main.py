# Community Events Planner App
# Alawode Wisdom Olabowale
# 29 - 10 - 2025

# --- 1. SETTING THE INITIAL PROGRAM STATE ---
# This is the global data structure accessed by all functions.
event_data = {
    "attendees": [],  # List: Used for simple, sequential data (names)
    "inventory_needed": {
        "Chairs": 20,
        "Tables": 5,
        "Water Bottles": 50
    },  # Dictionary: Used for key-value pairs (Item: Count)
    "volunteers": {
        "Sarah": "Setup & Decor",
        "Alex": "Registration Desk"
    }  # Dictionary: Used for key-value pairs (Name: Task)
}

# --- 2. FUNCTION DEFINITIONS (The Logic) ---

# Adding a name to the attendees
def add_attendee(name):
    # accesss the list by its key and uses .append() method
    event_data["attendees"].append(name)
    print(f"✅ {name} has signed up!")


# Updating the inventory 
def update_inventory(item, count):
    # using dictionary key assignment to set/update the item's count
    event_data["inventory_needed"][item] = count
    print(f"✅ INVENTORY: Updated {item} to required count of {count}.")

# Assigns a volunteer to a task.
def assign_volunteer(name, task):
    # uses dictionary key assignment to set/update the volunteer's task
    event_data["volunteers"][name] = task
    print(f"✅ VOLUNTEER: {name} has been assigned to {task}.")


# --- 5. DISPLAYING DATA WITH LOOPS AND CONDITIONALS ---
def display_status():
    """Views the program status by iterating over all data structures."""
    
    print("\n\n--- CURRENT EVENT STATUS ---")

    # A. Display Attendees (Using a for loop on a List)
    print("\n👤 ATTENDEE ROSTER:")
    if not event_data["attendees"]:
        print("    (No attendees signed up yet.)")
    else:
        # ITERATES through the list of attendees
        for name in event_data["attendees"]:
            print(f"    - {name}")

    # B. Display Inventory Needs (Using a for loop on a Dictionary)
    print("\n📦 INVENTORY REQUIRED:")
    # ITERATES through the dictionary's key-value pairs using .items()
    for item, count in event_data["inventory_needed"].items():
        print(f"    - {item}: {count} required")
        
        # C. Use a Conditional (if) inside the loop for an Alert
        # CONDITIONALS: Checks if the count is low.
        if count < 10 and count > 0:
            print("    🚨 LOW STOCK ALERT: Only a small quantity required.")
        elif count == 0:
             print("    ✅ ITEM REMOVED: No longer needed.")

    # D. Display Volunteers (Using a for loop on a Dictionary)
    print("\n🤝 VOLUNTEER ASSIGNMENTS:")
    if not event_data["volunteers"]:
        print("    (No volunteers currently assigned.)")
    else:
        # ITERATES through the dictionary's key-value pairs
        for name, task in event_data["volunteers"].items():
            print(f"    - {name}: {task}")
    print("----------------------------\n")

# --- 3 & 4. PROGRAM CONTROL FLOW (Loops and Conditionals) ---
def main_menu():
    while True:
        # Display menu
        print("\n--- Community Event Planner Menu ---")
        print("1. Add a New Attendee")
        print("2. Update Inventory Count")
        print("3. Assign a volunteer task")
        print("4. View Current Status")
        print("5. Exit Program")

        # Getting Input
        choice = input("Enter your choice (1 - 5): ").strip()

        # Logic block (Conditionals)
        
        # Choice 1: Adding Attendee
        if choice == "1":
            name = input("Enter attendee name : ")
            add_attendee(name)
    
        # Choice 2: Updating inventory
        elif choice == "2":
            item = input("Enter inventory item name (e.g., Chairs): ")
            try:
                # IMPORTANT: Count must be an integer (Error Handling with try/except)
                count = int(input(f"Enter required count for {item} : "))
                update_inventory(item, count)
            except ValueError:
                print("🚨 Error: Count must be a whole number. ")
        
        # Choice 3: Assigning a volunteer
        elif choice == "3":
            name = input("Enter volunteer name: ")
            task = input(f"Enter task for {name}: ")
            assign_volunteer(name,task)
    
        # Choice 4: Viewing Status (Calls the function with loops)
        elif choice == "4":
            display_status()

        # Choice 5: Exiting the program
        elif choice == "5":
            print("👋 See you next time! Goodbye.")
            # BREAK command stops the 'while True' loop
            break
    
        # Handling all other invalid inputs 
        else:
            print("🚫 Invalid choice. Please enter a number between 1 and 5.")
    
# --- STARTING THE APPLICATION ---
# This line ensures the function is called only when the script is run directly.
if __name__ == "__main__":
    main_menu()
