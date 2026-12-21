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

def select(title: str, values: list, cancel: str = "Cancel"):
    print("\n" + title)
    for number in range(len(values)):
        print(str(number + 1) + ": " + str(values[number]))
    if cancel:
        print("0: " + cancel)
    while True:
        answer = input("Select option number: ")
        if answer.isdigit() and 1 <= int(answer) <= len(values):
            return values[int(answer) - 1]
        if answer == "0" and cancel:
            return None
        print("Invalid Option, select an option from the numbers above")

def menu(title: str, options: dict, top_level: bool = False):
    while True:
        choice = select(title, list(options.keys()), "Exit" if top_level else "Back")
        if choice is None: return
        if isinstance(options[choice], dict):
            menu(choice.upper(), options[choice])
        else:
            options[choice]()

# Managing Members

def add_member():
    members = csv_to_dictionary("membership data.csv") 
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

def delete_member():
    members = csv_to_dictionary("membership data.csv")
    id_to_remove = input_with_options("Select Member ID to remove: ", list(members.keys()), "Assure you are attempting to remove a valid Member ID")
    del members[id_to_remove]
    dictionary_to_csv("membership data.csv", members , csv_headers("membership data.csv"))

def edit_member():
    members = csv_to_dictionary("membership data.csv")
    member_id = input_with_options("Select member to edit: ", list(members.keys()))
    field = select("Edit Field", ["First Name", "Surname", "Skill Level", "Credit"])
    match field:
        case("First Name"): members[member_id]["First Name"] = input("Input new first name: ")
        case("Surname"): members[member_id]["Surname"] = input("Input new surname: ")
        case("Skill Level"): members[member_id]["Skill Level"] = skill_level = input_with_options("Input skill level: ", 
            ["Beginner", "Improver", "Intermediate", "Advanced", "Club"], "Skill level must be Beginner, Improver, Intermediate, Advanced, or Club")
        case("Credit"): members[member_id]["Credit"] = input_number_in_range("Input member's credit: ")
        case None: return

    dictionary_to_csv("membership data.csv", members , csv_headers("membership data.csv"))

def view_member():
    members = csv_to_dictionary("membership data.csv")
    member_id = input_with_options("Select member ID to view: ",list(members.keys()))
    print("\nMember ID:", member_id)
    for field in members[member_id]:
        print(field + ":", members[member_id][field])

def list_members():
    members = csv_to_dictionary("membership data.csv")
    for member_id in members:
        print(member_id, members[member_id]["First Name"], members[member_id]["Surname"])

def search_members():
    members = csv_to_dictionary("membership data.csv")
    search_fields = ["First Name", "Surname", "Skill Level"]
    field = select("Search By", search_fields)
    match field:
        case("First Name"): search_term = input("Search: ")
        case("Surname"): search_term = input("Search: ")
        case("Skill Level"): search_term = input_with_options("Search: ", 
            ["Beginner", "Improver", "Intermediate", "Advanced", "Club"], "Skill level must be Beginner, Improver, Intermediate, Advanced, or Club")
        case None: return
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
def add_league():
    leagues = csv_to_dictionary("league data.csv")
    print("League")

# Running the league
def run_tournament():
    tournaments = csv_to_dictionary("tournament data.csv")
    print("Tournament")

# Round Robin 
def round_robin():
    members = csv_to_dictionary("members data.csv")
    players = []
    for member_id in members: 
        players.append(member_id)
        
    print(players)

# Final Round

# Analysis
def view_histories():
    histories = csv_to_dictionary("historic data.csv") 
    print("Histories")

# Run Tree 
menu("MAIN MENU", {
    "Members": {
        "Add Member": add_member,
        "Delete Member": delete_member,
        "Edit Member": edit_member,
        "View Member": view_member,
        "List Members": list_members,
        "Search Members": search_members},
    "Leagues": {
        "Add League": add_league},
    "Tournament": {
        "Run Tournament": run_tournament,
        "Round Robin": round_robin},
    "Historic Data": {
        "See Histories": view_histories}},
    top_level=True)
