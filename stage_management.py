import json

stages = []

def add_stage():
    
    while True:
        name = input("Enter stage name: ").strip()
        if name:
            break
        print("Stage name cannot be empty.")

    capacity = int(input("Enter stage capacity: "))
    while True:
        location = input("Enter stage location: ").strip()
        if location:
            break
        print("stage location cannot be empty.")


    stage = {"name": name, "capacity": capacity, "location":location}

    stages.append(stage)
    save_stages()

    print("Stage successfullty added!")



def view_stages():
    if len(stages) == 0:
        print("No stages have been added yet.")
    else:
        for stage in stages:
            print("-----------------------------")
            print("Stage Name:", stage["name"] )
            print("Capacity:", stage["capacity"] )
            print("Location:", stage["location"])

def update_stage():
    name = input("Enter the updated name of the stage you want to change: ")

    for stage in stages:
        if stage["name"] == name:
            print("Stage found!")

            stage["name"] = input("Enter the new stage name: ")
            stage["capacity"] = int(input("Enter the new capacity: "))
            stage["location"] = input("Enter the new location: ")
            save_stages()
            print("stage updated!")
            
            return
        print("stage not found.")


def delete_stage():
    name = input("Enter the name of the stage you want to delete: ")

    for stage in stages:
        if stage["name"] == name:
            stages.remove(stage)
            save_stages()
            print("Stage deleted!")
            return

    print("stage not found.")


def stage_menu():
    while True:
        print("\n-----Stage Management-----")
        print("1. Add Stage")
        print("2. View Stages")
        print("3. Update Stage")
        print("4. Delete Stage")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_stage()
        elif choice == "2":
            view_stages()
        elif choice == "3":
            update_stage()
        elif choice == "4":
            delete_stage()
        elif choice == "5":
            print("Exiting Stage Management.")
            break
        else:
            print("Invalid. Please choose another option.")



def save_stages():
    with open("stages.json","w") as file:
        json.dump(stages, file, indent=4)
    print("Stages saved!")

def load_stages():
    global stages

    try:
        with open("stages.json", "r") as file:
            stages = json.load(file)
    except FileNotFoundError:
        stages = []

load_stages()
stage_menu()
