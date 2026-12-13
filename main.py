# Imports & Globals

# Functions
def csv_to_dictionary(directory:str): # Extracts a dictionary from a given CSV
    try:
        with open(directory, "r") as file:
            lines = file.read().splitlines()
        headers = lines[0].split(",") # Pull headers out of csv, don't put as member but use as keys
        headersize = len(headers)
        data = {}
        for line in lines[1:]: 
            values =  line.split(",")
            row_id = int(values[0])
            data[row_id] = {}
            for element in range(1, headersize):
                data[row_id][headers[element]] = values[element]
        return data
    except Exception as e: print(e)

def dictionary_to_csv(directory:str, data:dict, headers:list): # Refills a CSV from a dictionary
    try:
        with open(directory, "w") as file:
            file.write(",".join(headers) + "\n") # Write headers to csv
            for row_id in data: # Go through item by item and populate rows from key-value pairs before writing to file
                row = [str(row_id)] 
                for header in headers[1:]:
                    row.append(str(data[row_id][header]))
                file.write(",".join(row) + "\n")
    except Exception as e: print(e)

def csv_headers(directory: str): # Get headers from a csv file
    try:
        with open(directory, "r") as file:
            lines = file.read().splitlines()
        return lines[0].split(",") 
    except Exception as e: print(e)

def menu(title: str, options: dict): # Generate a numberic menu from a dictionary of options
    print("\n" + title)
    for option in options:
        print(str(option) + ": " + options[option])
    while True:
        choice = input("Select option number: ")
        if choice.isdigit() and int(choice) in options:
            return int(choice)
        print("Invalid Option, select an option from the numbers above")

def input_with_options(prompt: str, options: list, error: str = "Assure your answer is a valid option"): # Get a value which can be found in a list
    while True:
        answer = input(prompt)
        for option in options:
            if str(answer).lower() == str(option).lower():
                return option
        print(error)

def input_number_in_range(prompt: str, higher: float = float("inf"), lower: float = 0, error: str = "Assure your answer is a number in range"):
    while True:
        value = input(prompt)
        try:
            value = float(value)
            if lower <= value <= higher:
                return value
        except: pass
        print(error)


# Managing Members
def member_menu():
    members = csv_to_dictionary("membership data.csv") 
    match menu("EDIT MEMBER LIST", {
            1: "Add Member", 
            2: "Delete Member",
            3: "Edit Member",
            4: "View Member",
            5: "List Members",
            6: "Search Members",
            0: "Exit"}):
        case(1):
            member_id = input("Input new member ID, no answer for default: ") or max(members, default = 0) + 1
            first_name = input("Input new first name: ")
            last_name = input("Input new surname: ")
            skill_level = input_with_options("Input skill level: ", ["Beginner", "Improver", "Intermediate", "Advanced", "Club"], 
                                            "Skill level must be Beginner, Improver, Intermediate, Advanced, or Club")
            credit = input_number_in_range("Input member's credit: ")
            league = input_with_options("Is player in a league?: ",["Yes", "No"], "Answer must be Yes or No")

            members[member_id] = {
            "First Name": first_name,
            "Surname": last_name,
            "Skill Level": skill_level,
            "Credit": credit,
            "League": league}

            dictionary_to_csv("membership data.csv", members , csv_headers("membership data.csv"))

        case(2):
            id_to_remove = input_with_options("Select Member ID to remove: ", list(members.keys()), "Assure you are attempting to remove a valid Member ID")
            del members[id_to_remove]
            dictionary_to_csv("membership data.csv", members , csv_headers("membership data.csv"))

        case(3):
            member_id = input_with_options("Select member to edit: ", list(members.keys()))
            field = menu("Edit Field", {1: "First Name", 2: "Surname", 3: "Skill Level", 4: "Credit"})
            match field:
                case(1): members[member_id]["First Name"] = input("Input new first name: ")
                case(2):  members[member_id]["Surname"] = input("Input new surname: ")
                case(3):  members[member_id]["Skill Level"] = skill_level = input_with_options("Input skill level: ", 
                    ["Beginner", "Improver", "Intermediate", "Advanced", "Club"], "Skill level must be Beginner, Improver, Intermediate, Advanced, or Club")
                case(4):  members[member_id]["Credit"] = input_number_in_range("Input member's credit: ")

            dictionary_to_csv("membership data.csv", members , csv_headers("membership data.csv"))

        case(4): 
            member_id = input_with_options("Select member ID to view: ",list(members.keys()))
            print("\nMember ID:", member_id)
            for field in members[member_id]:
                print(field + ":", members[member_id][field])

        case(5):
            for member_id in members:
                print(member_id, members[member_id]["First Name"], members[member_id]["Surname"])

        case(6):
            search_fields = {1: "First Name", 2: "Surname", 3: "Skill Level"}
            search_type = menu("Search By", search_fields)
            field = search_fields[search_type]
            match search_type:
                case(1): search_term = input("Search: ")
                case(2): search_term = input("Search: ")
                case(3): search_term = input_with_options("Search: ", 
                    ["Beginner", "Improver", "Intermediate", "Advanced", "Club"], "Skill level must be Beginner, Improver, Intermediate, Advanced, or Club")
            matches = []
            for member_id in members:
                if search_term.lower() in members[member_id][field].lower():
                    matches.append(member_id)
            if len(matches) == 0:
                print("No matching members found")
            else:
                print("\n" + str(len(matches)) + " Matches Found")
                for member_id in matches:
                    print(member_id,":",members[member_id]["First Name"],members[member_id]["Surname"])

# Creating the League
def league_menu():
    leagues = csv_to_dictionary("league data.csv") 
    match menu("LEAGUES", {
            1: "Add League", 
            0: "Exit"}):
        case(1): print("League")

# Running the league
def tournament_menu():
    tournaments = csv_to_dictionary("tournament data.csv") 
    match menu("TOURNAMENTS", {
            1: "Run Tournament", 
            0: "Exit"}):
        case(1): print("Tournament")

# Final Round

# Historic Data
def histories_menu():
    histories = csv_to_dictionary("historic data.csv") 
    match menu("HISTORIES", {
            1: "See Histories", 
            0: "Exit"}):
        case(1): print("Histories")

# Run Tree 
match menu("MAIN MENU", {
        1: "Members", 
        2: "Leagues",
        3: "Tournament",
        4: "Historic Data",
        0: "Exit"}):
    case(1): member_menu()
    case(2): league_menu()
    case(3): tournament_menu()