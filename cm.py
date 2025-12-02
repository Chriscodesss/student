import json
import os

FEEDBACK_FILE = "feedback_data.json"

def load_feedback():
    if os.path.exists(FEEDBACK_FILE):
        with open(FEEDBACK_FILE, "r") as f:
            return json.load(f)
    return []

def save_feedback(feedback_list):
    with open(FEEDBACK_FILE, "w") as f:
        json.dump(feedback_list, f, indent=4)

def add_feedback():
    name = input("Enter student name: ")
    course = input("Enter course name: ")
    rating = input("Enter rating (1–5): ")
    comments = input("Enter comments: ")

    entry = {
        "name": name,
        "course": course,
        "rating": rating,
        "comments": comments
    }

    feedback_list.append(entry)
    save_feedback(feedback_list)
    print("\nFeedback added successfully!\n")

def view_feedback():
    if not feedback_list:
        print("\nNo feedback available.\n")
        return

    print("\n---- All Feedback ----")
    for i, fb in enumerate(feedback_list, 1):
        print(f"\nFeedback #{i}")
        print(f"Name: {fb['name']}")
        print(f"Course: {fb['course']}")
        print(f"Rating: {fb['rating']}")
        print(f"Comments: {fb['comments']}")

def search_feedback():
    name = input("Enter student name to search: ")
    results = [fb for fb in feedback_list if fb["name"].lower() == name.lower()]

    if not results:
        print("\nNo feedback found for that name.\n")
        return

    print("\n---- Search Results ----")
    for fb in results:
        print(f"\nName: {fb['name']}")
        print(f"Course: {fb['course']}")
        print(f"Rating: {fb['rating']}")
        print(f"Comments: {fb['comments']}")

def main_menu():
    while True:
        print("\n--- Student Feedback System ---")
        print("1. Add Feedback")
        print("2. View All Feedback")
        print("3. Search Feedback")
        print("4. Exit")

        choice = input("Choose an option (1–4): ")

        if choice == "1":
            add_feedback()
        elif choice == "2":
            view_feedback()
        elif choice == "3":
            search_feedback()
        elif choice == "4":
            print("Exiting system. Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

feedback_list = load_feedback()

main_menu()