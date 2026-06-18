from pickle import load, dump
import os

def validate_date(date_str):
    """Validate date format dd-mm-yyyy"""
    if len(date_str) != 10 or date_str[2] != "-" or date_str[5] != "-":
        return False
    day = date_str[0:2]
    month = date_str[3:5]
    year = date_str[6:]
    if not (day.isdecimal() and month.isdecimal() and year.isdecimal()):
        return False
    return True

def load_all_sessions():
    """Load all sessions from file"""
    data = []
    if not os.path.exists("session.dat"):
        return data
    try:
        with open("session.dat", "rb") as f:
            while True:
                try:
                    data.append(load(f))
                except EOFError:
                    break
    except:
        pass
    return data

def add():
    """Add a new session"""
    data = load_all_sessions()
    session = dict()
    
    # Calculate next ID
    session["id"] = len(data) + 1 if data else 1
    
    # Get date
    session["date"] = input("Select the session date (dd-mm-yyyy): ")
    while not validate_date(session["date"]):
        session["date"] = input("Invalid format! Please use dd-mm-yyyy: ")
    
    # Get session type
    session["type"] = input("The session type (cardio/sparring/training/etc): ")
    
    # Get duration
    while True:
        try:
            session["duration"] = int(input("Duration of the session (in minutes): "))
            break
        except ValueError:
            print("Please enter a valid number!")
    
    # Get notes
    session["note"] = input("Notes: ")
    
    # Get intensity
    while True:
        try:
            session["intensity"] = int(input("Intensity of the session (1-10): "))
            if 1 <= session["intensity"] <= 10:
                break
            else:
                print("Please enter a number between 1 and 10!")
        except ValueError:
            print("Please enter a valid number!")
    
    # Save to file
    data.append(session)
    with open("session.dat", "wb") as f:
        for s in data:
            dump(s, f)
    
    print(f"\nSession #{session['id']} added successfully!\n")

def view():
    """View sessions"""
    data = load_all_sessions()
    
    if not data:
        print("\nNo sessions in the file!\n")
        return
    
    choice = input("View 'all' sessions or by 'id'? (all/id): ").lower()
    
    if choice == "all":
        print("\n" + "="*60)
        for session in data:
            print_session(session)
        print("="*60 + "\n")
    elif choice == "id":
        try:
            session_id = int(input("Enter session ID: "))
            found = False
            for session in data:
                if session["id"] == session_id:
                    print("\n" + "="*60)
                    print_session(session)
                    print("="*60 + "\n")
                    found = True
                    break
            if not found:
                print(f"\nSession #{session_id} not found!\n")
        except ValueError:
            print("Please enter a valid ID!\n")
    else:
        print("Invalid choice!\n")

def print_session(session):
    """Print a formatted session"""
    print(f"ID: {session['id']}")
    print(f"Date: {session['date']}")
    print(f"Type: {session['type']}")
    print(f"Duration: {session['duration']} minutes")
    print(f"Notes: {session['note']}")
    print(f"Intensity: {session['intensity']}/10")
    print("-"*60)

def update():
    """Update an existing session"""
    data = load_all_sessions()
    
    if not data:
        print("\nNo sessions in the file!\n")
        return
    
    try:
        session_id = int(input("Enter the session ID to update: "))
    except ValueError:
        print("Please enter a valid ID!\n")
        return
    
    found_index = -1
    for i, session in enumerate(data):
        if session["id"] == session_id:
            found_index = i
            break
    
    if found_index == -1:
        print(f"\nSession #{session_id} not found!\n")
        return
    
    session = data[found_index]
    print("\nWhat do you want to update?")
    print("1. Update all fields")
    print("2. Update specific field")
    choice = input("Choose (1/2): ").lower()
    
    if choice == "1":
        session["date"] = input("Select the session date (dd-mm-yyyy): ")
        while not validate_date(session["date"]):
            session["date"] = input("Invalid format! Please use dd-mm-yyyy: ")
        
        session["type"] = input("The session type: ")
        
        while True:
            try:
                session["duration"] = int(input("Duration (in minutes): "))
                break
            except ValueError:
                print("Please enter a valid number!")
        
        session["note"] = input("Notes: ")
        
        while True:
            try:
                session["intensity"] = int(input("Intensity (1-10): "))
                if 1 <= session["intensity"] <= 10:
                    break
                else:
                    print("Please enter a number between 1 and 10!")
            except ValueError:
                print("Please enter a valid number!")
    
    elif choice == "2":
        print("\nAvailable fields: date, type, duration, note, intensity")
        field = input("Which field to update? ").lower()
        
        if field == "date":
            session["date"] = input("New date (dd-mm-yyyy): ")
            while not validate_date(session["date"]):
                session["date"] = input("Invalid format! Please use dd-mm-yyyy: ")
        elif field == "type":
            session["type"] = input("New session type: ")
        elif field == "duration":
            while True:
                try:
                    session["duration"] = int(input("New duration (in minutes): "))
                    break
                except ValueError:
                    print("Please enter a valid number!")
        elif field == "note":
            session["note"] = input("New notes: ")
        elif field == "intensity":
            while True:
                try:
                    session["intensity"] = int(input("New intensity (1-10): "))
                    if 1 <= session["intensity"] <= 10:
                        break
                    else:
                        print("Please enter a number between 1 and 10!")
                except ValueError:
                    print("Please enter a valid number!")
        else:
            print("Invalid field!\n")
            return
    else:
        print("Invalid choice!\n")
        return
    
    # Save updated data
    with open("session.dat", "wb") as f:
        for s in data:
            dump(s, f)
    
    print(f"\nSession #{session_id} updated successfully!\n")

def delete():
    """Delete a session"""
    data = load_all_sessions()
    
    if not data:
        print("\nNo sessions in the file!\n")
        return
    
    try:
        session_id = int(input("Enter the session ID to delete: "))
    except ValueError:
        print("Please enter a valid ID!\n")
        return
    
    found_index = -1
    for i, session in enumerate(data):
        if session["id"] == session_id:
            found_index = i
            break
    
    if found_index == -1:
        print(f"\nSession #{session_id} not found!\n")
        return
    
    deleted_session = data.pop(found_index)
    
    # Renumber remaining sessions
    for i, session in enumerate(data):
        session["id"] = i + 1
    
    # Save updated data
    with open("session.dat", "wb") as f:
        for s in data:
            dump(s, f)
    
    print(f"\nSession #{session_id} deleted successfully!\n")

def main_menu():
    """Main menu"""
    while True:
        print("="*60)
        print("BOXING TRACKER")
        print("="*60)
        print("1. Add a new session")
        print("2. View sessions")
        print("3. Update a session")
        print("4. Delete a session")
        print("5. Exit")
        print("="*60)
        
        choice = input("Choose an option (1-5): ").strip()
        
        if choice == "1":
            add()
        elif choice == "2":
            view()
        elif choice == "3":
            update()
        elif choice == "4":
            delete()
        elif choice == "5":
            print("\nGoodbye!\n")
            break
        else:
            print("\nInvalid choice! Please try again.\n")

if __name__ == "__main__":
    main_menu()

    