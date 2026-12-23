# Imports & Globals
files = {
    "membership data.csv": "Membership Number,First Name,Surname,Skill Level,Credit,League",
    "league data.csv": "League ID,Name,Skill Level,Entry Fee,Players,Status",
    "tournament data.csv": "Match ID,League ID,Round,Player 1,Player 2,Score 1,Score 2" # Undecided
}

for filename, headers in files.items():
    # Generate csvs with headers if currently missing
    try:
        with open(filename, "x") as file:
            file.write(headers + "\n")
    except FileExistsError:
        pass

# Reusable array of possible skill levels
skill_levels = ["Beginner", "Improver", "Intermediate", "Advanced", "Club"]

# Functions
def csv_to_dictionary(directory:str): 
    # Extracts a dictionary from a given CSV
    try:
        with open(directory, "r") as file:
            lines = file.read().splitlines()
        headers = lines[0].split(",") # Pull headers out of csv, don't put as member but use as keys
        headersize = len(headers)
        data = {}
        for line in lines[1:]: # Creates a dictionary identified by csv row with all row data
            values =  line.split(",")
            row_id = int(values[0])
            data[row_id] = {}
            for element in range(1, headersize):
                data[row_id][headers[element]] = values[element]
        return data
    except Exception as e: print(e)

def dictionary_to_csv(directory:str, data:dict, headers:list): 
    # Refills a CSV from a dictionary
    try:
        with open(directory, "w") as file:
            file.write(",".join(headers) + "\n") # Write headers to csv
            for row_id in data: # Go through item by item and populate rows from key-value pairs before writing to file
                row = [str(row_id)] 
                for header in headers[1:]:
                    row.append(str(data[row_id][header]))
                file.write(",".join(row) + "\n")
    except Exception as e: print(e)

def csv_headers(directory: str): 
    # Get headers from a csv file
    try:
        with open(directory, "r") as file:
            lines = file.read().splitlines()
        return lines[0].split(",") 
    except Exception as e: print(e)

def input_with_options(prompt: str, options: list, error: str = "Assure your answer is a valid option"): 
    # Get a value which can be found in a list
    while True:
        answer = input(prompt)
        for option in options:
            if str(answer).lower() == str(option).lower():
                return option
        print(error)

def input_number_in_range(prompt: str, higher: float = float("inf"), lower: float = 0, error: str = "Assure your answer is a number in range"):
    # Gets a numerical value between an optional maximum and minimum
    while True:
        value = input(prompt)
        try:
            value = float(value)
            if lower <= value <= higher:
                return value
        except: pass
        print(error)

def select(title: str, values: list, cancel: str = "Cancel"):
    # Creates a selection menu from a list of options, assigning a number to each, and 0 escapes the selection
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
    # Serves select() menus based on a flow dictionary, allowing for going "back"
    while True:
        # Traverse the tree of options dynamically, stepping up and down through the path
        choice = select(title, list(options.keys()), "Exit" if top_level else "Back")
        if choice is None: return
        if isinstance(options[choice], dict):
            menu(choice.upper(), options[choice])
        else:
            # Leaves (options) are always functions
            options[choice]()

# Managing Members
def add_member(): 
    # Adds a member by asking for a variety of data 
    members = csv_to_dictionary("membership data.csv") 
    member_id = input("Input new member ID, no answer for default: ") or max(members, default = 0) + 1
    first_name = input("Input new first name: ")
    last_name = input("Input new surname: ")
    skill_level = input_with_options("Input skill level: ", skill_levels, 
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
    # Deletes a member entirely from the record, removing IDs is dangerous but confirmation is performed
    members = csv_to_dictionary("membership data.csv")
    id_to_remove = input_with_options("Select Member ID to remove: ", list(members.keys()), "Assure you are attempting to remove a valid Member ID")
    confirm = input_with_options("Are you sure you wish to delete member " + str(id_to_remove) + "? this may break things: ",
                                ["Yes", "No"], "Answer must be Yes or No")
    if confirm == "Yes": del members[id_to_remove]
    else: return
    dictionary_to_csv("membership data.csv", members , csv_headers("membership data.csv"))

def edit_member():
    # Permutates a member, asking for a single field to edit and allowing a clean input
    members = csv_to_dictionary("membership data.csv")
    member_id = input_with_options("Select member to edit: ", list(members.keys()))
    field = select("Edit Field, None to exit:", ["First Name", "Surname", "Skill Level", "Credit"])
    match field:
        case("First Name"): members[member_id]["First Name"] = input("Input new first name: ")
        case("Surname"): members[member_id]["Surname"] = input("Input new surname: ")
        case("Skill Level"): members[member_id]["Skill Level"] = input_with_options("Input skill level: ", 
            skill_levels, "Skill level must be Beginner, Improver, Intermediate, Advanced, or Club")
        case("Credit"): members[member_id]["Credit"] = input_number_in_range("Input member's credit: ")
        case None: return

    dictionary_to_csv("membership data.csv", members , csv_headers("membership data.csv"))

def view_member():
    # Prints all the information of a member to the console based on member ID
    members = csv_to_dictionary("membership data.csv")
    member_id = input_with_options("Select member ID to view: ",list(members.keys()))
    print("\nMember ID:", member_id)
    for field in members[member_id]:
        print(field + ":", members[member_id][field])

def list_members():
    # Lists all the ID's and names of all members
    members = csv_to_dictionary("membership data.csv")
    for member_id in members:
        print(member_id, members[member_id]["First Name"], members[member_id]["Surname"])

def search_members():
    # Allows the user to search for a member based on first name, last name, or skill level, and lists all fitting
    members = csv_to_dictionary("membership data.csv")

    field = select("Search By", ["First Name", "Surname", "Skill Level"])
    match field:
        case("First Name"): search_term = input("Search: ")
        case("Surname"): search_term = input("Search: ")
        case("Skill Level"): search_term = input_with_options("Search: ", skill_levels, 
            "Skill level must be Beginner, Improver, Intermediate, Advanced, or Club")
        case None: return
    matches = []
    # Searches all members for where at the field the input matches the value, and adds them to a list
    for member_id in members:
        if search_term.lower() in members[member_id][field].lower():
            matches.append(member_id)
    # Handles success and failure and prints ID, firstname, lastname and skill for each matching member
    if len(matches) == 0:
        print("No matching members found")
    else:
        print("\n" + str(len(matches)) + " Matches Found")
        for member_id in matches:
            print(member_id,
                ":",members[member_id]["First Name"],
                members[member_id]["Surname"],
                "-",members[member_id]["Skill Level"])

# Creating the League
def add_league():
    # Creates a league with ID, Name, Fee, Skill, and Players, which handles validation and player input
    leagues = csv_to_dictionary("league data.csv")
    members = csv_to_dictionary("membership data.csv")  

    league_id = max(leagues, default=0) + 1

    # Assure the league name isnt reused, while not necessarily a problem codewise this would be confusing for users
    while True:
        name = input("League name: ").strip()
        if name and name.lower() not in [league["Name"].lower() for league in leagues.values()]: break
        print("League name must be unique")

    skill = input_with_options("League skill level: ",["Improver", "Intermediate", "Advanced"])
    fee = input_number_in_range("Entry fee: ")
    player_count = int(input_number_in_range("Number of players: ", 10, 4))
    players = []

    # Asks for each player who will be in the league, assuring they are valid options
    while len(players) < player_count:
        member_id = input_with_options(
            "Select Player " + str(len(players) + 1) + " ID: (0 to cancel): ",
            list(members.keys()) + [0]
        )

        if member_id == 0: 
            print("League creation cancelled")
            return

        member = members[member_id]

        # Check that a selected player is allowed to join the league under all exempting criteria 
        if member_id in players:
            print("Player already selected")
        elif member["Skill Level"] in ["Beginner", "Club"]:
            print("Beginners and Club players cannot enter leagues")
        elif skill_levels.index(member["Skill Level"]) > skill_levels.index(skill):
            print("Player exceeds the league's skill level")
        elif float(member["Credit"]) < fee:
            print("Player has insufficient credit")
        elif member["League"] == "Yes":
            print("Player is already participating in a league")
        else:
            players.append(member_id)
            print("Player successfully added")

    # Permutate each member to subtract costs and sets them to be in a league
    for member_id in players:
        members[member_id]["Credit"] = float(members[member_id]["Credit"]) - fee
        members[member_id]["League"] = "Yes"

    # Permutate league at id to the submitted information
    leagues[league_id] = {
        "Name": name,
        "Skill Level": skill,
        "Entry Fee": fee,
        "Players": ";".join(str(member_id) for member_id in players),
        "Status": "Active"
    }

    dictionary_to_csv("league data.csv", leagues, csv_headers("league data.csv"))
    dictionary_to_csv("membership data.csv", members , csv_headers("membership data.csv"))
    print("\nLeague ", name, "Registered as ID", league_id)

# Running the league
def run_tournament():
    tournaments = csv_to_dictionary("tournament data.csv")
    print("Tournament")

    # Loading the leagues and tournaments data 
    leagues = csv_to_dictionary("league data.csv")
    tournaments = csv_to_dictionary("tournament data.csv")

    # Checking if there are any leagues 
    if not leagues:
        print("There are no leagues")
        return
    # Selecting a valid league 
    valid_league = False

    # Displaying the available leagues
    print("\nAvailable Leagues")
    for league_id in leagues:
        if leagues[league_id]["Status"] == "Active":
            print(league_id, "-", leagues[league_id]["Name"])

    while valid_league == False:
        league_id = int(input("Enter a league ID"))

        if league_id not in leagues:
            print("League ID doesnt exist")
        elif leagues[league_id]["Status"] != "Active":         # If the league ID exists but the league is not active
            print("This league is not active")
        else:
            print("League selected")
            valid_league = True            

def valdiate_scores():
    valid_score = False  #Starts at False because we haven't checked it 
    # info for the inputs 
    print("Please enter whole number from 0 and 30. ")
    
    # Entering scores
    while valid_score == False:
        score_1 = int(input("Enter score of Player 1: "))
        score_2 = int(input("Enter score of Player 2: "))

        # Validation of the scores
        if score_1 < 0 or score_2 < 0:
            print("Please enter a valid score")
        elif score_1 > 30 or score_2 > 30:
            print("Scores cant be over 30")
        elif score_1 == 30 and score_2 == 30:
            print("The game ended in a tie")
            valid_score = True
        elif score_1 == 21 and score_2 <= 19:         # normal win 21 vs 19 (or less)
            print("Player 1 won")
            valid_score = True
        elif score_1 <= 19 and score_2 == 21:         # normal win 19 (or less) vs 21
            print("Player 2 won")
            valid_score = True
        elif score_1 > 21 and score_1 - score_2 == 2:        # Checks if player 1 won in overtime
            print("Player 1 won")
            valid_score = True
        elif score_2 > 21 and score_2 - score_1 == 2:        # Checks if player 2 won in overtime
            print("Player 2 won")
            valid_score = True
        else:
            print("This scores are not valid, please try again ")
    return score_1, score_2                                #Returns the scores after they are valid


        

# Round Robin 
def round_robin():
    leagues = csv_to_dictionary("league data.csv")    # Loads data from the league

    # Checks if there are any leagues 
    if not leagues:
        print("No leagues available")
        return

    # Selects the league
    available_leagues = list(leagues.keys())
    league_id = input_with_options("Select League ID: ", available_leagues)
    
    # Gets the players from the league that we selected 
    selected_league = leagues[league_id]
    players_ids = selected_league["Players"]   # Gets ids in a string 
    players = players_ids.split(";")    # Converts string into list

    # Changes the IDs into integers
    for i in range(len(players)):
        players[i] = int(players[i])
        
    # Add a BYE if the number of players is odd
    if len(players) % 2 != 0:
        players.append(None)

    # Gets the number of rounds
    number_of_rounds = len(players) - 1
    # Gets the number of pairs per round
    pairs_per_round = len(players) // 2

    # Generates each round
    for round_number in range(1, number_of_rounds + 1):
        print("\nRound", round_number)
    
        # Generates pairs of players for the matches
        for i in range(pairs_per_round):
            player_1 = players[i]
            player_2 = players[-1 - i]   # We use -1 so it grabs the last player in the list

            if player_1 is None:
                print(player_2, "has a BYE week")
            elif player_2 is None:
                print(player_1, "has a BYE week")
            else:
                print(player_1, "vs", player_2)
        
        # pop() removes the last player from the list and returns their ID
        # We store this ID in a variable so we can use it in the next step
        last_player = players.pop()

        # insert() places the last player at index 1 (second position)
        # This moves the remaining players one position to the right, keeping the first player fixed and creating new matches for the next round
        players.insert(1, last_player)

# Final Round

# Analysis
def view_histories():
    histories = csv_to_dictionary("historic data.csv") 
    print("Histories")

# Run Tree 
# This is the main flow controller, it runs like a tree from MAIN MENU down branches, until a user selects a leaf which calls a function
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
