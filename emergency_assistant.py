contacts = {
    "National Emergency": "112",
    "Police": "100",
    "Fire": "101",
    "Ambulance": "108",
    "Women Helpline": "181 / 1091",
    "Child Helpline": "1098",
    "Cyber Crime": "1930",
    "Disaster Management": "1078",
    "Railway": "139",
    "Railway Security": "182",
    "Road Accident": "1073",
    "LPG Emergency": "1906",
    "Senior Citizen": "14567",
    "Tourist Helpline": "1363",
    "Anti-Ragging": "1800-180-5522",
    "Health Helpline": "104",
    "National Legal Aid": "15100"
}

guidance = {
    "Fire": [
        "Stay calm and move to a safe place.",
        "Use the nearest safe exit.",
        "Do not use elevators.",
        "Call emergency services."
    ],
    "Road Accident": [
        "Move away from traffic if it is safe.",
        "Call emergency services.",
        "Do not move an injured person unnecessarily.",
        "Keep the area clear for emergency help."
    ],
    "Medical Emergency": [
        "Stay calm and call emergency services.",
        "Keep the person in a safe position.",
        "Do not give medicine without proper knowledge.",
        "Provide the exact location to responders."
    ],
    "Earthquake": [
        "Drop, cover and hold on.",
        "Stay away from windows.",
        "Do not use elevators.",
        "Move to a safe open area when possible."
    ],
    "Flood": [
        "Move to higher ground.",
        "Do not walk or drive through moving water.",
        "Stay away from electrical equipment in wet areas.",
        "Follow instructions from local authorities."
    ]
}


def show_emergency_contacts():
    print("\nGovernment Safety Helplines")
    print()

    for name, number in contacts.items():
        print(f"{name}: {number}")


def show_guidance():
    situations = list(guidance.keys())

    print("\nEmergency Guidance")
    print()

    for i, situation in enumerate(situations, 1):
        print(f"{i}. {situation}")

    try:
        choice = int(input("\nChoose an emergency: "))

        if 1 <= choice <= len(situations):
            situation = situations[choice - 1]

            print(f"\n{situation}")
            print()

            for step in guidance[situation]:
                print("-", step)
        else:
            print("Invalid choice.")

    except ValueError:
        print("Please enter a number.")


def show_safety_tips():
    tips = [
        "Keep important emergency numbers saved.",
        "Never share passwords, PINs or OTPs.",
        "Keep a basic first-aid kit available.",
        "Stay aware of your surroundings.",
        "Tell someone when travelling to an unfamiliar place.",
        "Keep your phone charged during travel.",
        "Avoid clicking suspicious links or messages."
    ]

    print("\nSafety Tips")
    print()

    for tip in tips:
        print("-", tip)


def add_personal_contact():
    print("\nAdd Personal Emergency Contact")
    print()

    name = input("Enter name: ").strip()
    relation = input("Enter relationship: ").strip()
    phone = input("Enter phone number: ").strip()

    if name and relation and phone:
        with open("contacts.txt", "a") as file:
            file.write(f"{name}|{relation}|{phone}\n")

        print("\nContact saved successfully.")
    else:
        print("\nPlease enter all details.")


def view_personal_contacts():
    print("\nPersonal Emergency Contacts")
    print()

    try:
        with open("contacts.txt", "r") as file:
            saved_contacts = file.readlines()

        if not saved_contacts:
            print("No contacts saved.")
            return

        for i, contact in enumerate(saved_contacts, 1):
            details = contact.strip().split("|")

            if len(details) == 3:
                print(f"{i}. {details[0]} - {details[1]} - {details[2]}")

    except FileNotFoundError:
        print("No contacts saved yet.")


def main():
    while True:
        print("\nEmergency Contact & Safety Assistant")
        print()
        print("1. Government Safety Helplines")
        print("2. Emergency Guidance")
        print("3. Safety Tips")
        print("4. Add Personal Contact")
        print("5. View Personal Contacts")
        print("6. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            show_emergency_contacts()

        elif choice == "2":
            show_guidance()

        elif choice == "3":
            show_safety_tips()

        elif choice == "4":
            add_personal_contact()

        elif choice == "5":
            view_personal_contacts()

        elif choice == "6":
            print("\nThank you for using the Safety Assistant.")
            break

        else:
            print("\nInvalid choice. Please select 1 to 6.")


print("Emergency Contact & Safety Assistant")
print("India Safety Information")

main()