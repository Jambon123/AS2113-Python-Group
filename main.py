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
    field = select("Edit Field", ["First Name", "Surname", "Skill Level", "Credit"])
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

# The members and leagues dictionaries below come from csv_to_dictionary(), so they use the CSV column names:
#   members = {membership_number: {"First Name", "Surname", "Skill Level", "Credit", "League"}}  (values are text from the CSV)
#   leagues = {league_id: {"Name", "Skill Level", "Entry Fee", "Players", "Status"}}  ("Players" is the member IDs joined by ";")

# Gives each league level a number so levels can be compared, and leaves out Beginner and Club so they are always rejected.
RANK = {"Improver": 1, "Intermediate": 2, "Advanced": 3}

# The smallest and largest number of players the brief allows in a league.
MIN_PLAYERS = 4
MAX_PLAYERS = 10


# Checks a player's skill against the league level by comparing their rank numbers.
def skill_ok(player_skill, league_level):
    """Return True if a player's skill is allowed in a league of this level."""
    return player_skill in RANK and RANK[player_skill] <= RANK[league_level]


# Asks for a unique league name, repeating until it is valid or the user cancels.
def ask_league_name(leagues):
    """Ask for a league name that isn't blank or already used. Returns None if cancelled."""
    while True:
        # Reads the name and removes any accidental spaces.
        name = input("League name (q to cancel): ").strip()
        # Cancels the setup if the user typed q.
        if name.lower() == "q":
            return None
        # Rejects a blank name, a name with a comma (it would break the CSV file) or one already in use, and otherwise accepts it.
        if name == "":
            print("The name can't be blank.")
        elif "," in name:
            print("The name can't contain a comma.")
        elif name.lower() in [league["Name"].lower() for league in leagues.values()]:
            print("A league with that name already exists. Please choose another.")
        else:
            return name


# Asks for the league's skill level, repeating until it is valid or the user cancels.
def ask_league_level():
    """Ask for the league's maximum skill level. Returns None if cancelled."""
    while True:
        level = input("League level (Improver/Intermediate/Advanced, q to cancel): ")
        # Tidies the text so "advanced" and "ADVANCED" both match the names in RANK.
        level = level.strip().capitalize()
        # Cancels the setup if the user typed q (which capitalize() has turned into "Q").
        if level == "Q":
            return None
        # Accepts the level if it is one of the three allowed ones.
        if level in RANK:
            return level
        print("That isn't a valid level. Please try again.")


# Asks for an entry fee above zero, repeating until it is valid or the user cancels.
def ask_entry_fee():
    """Ask for an entry fee above zero. Returns None if cancelled."""
    while True:
        answer = input("Entry fee in pounds (q to cancel): ").strip()
        # Cancels the setup if the user typed q.
        if answer.lower() == "q":
            return None
        # Turns the text into a number, and asks again if it isn't one.
        try:
            fee = float(answer)
        except ValueError:
            print("Please enter a number, for example 5 or 2.50.")
            continue
        # Rejects a fee of zero or less, and otherwise accepts it.
        if fee <= 0:
            print("The fee must be more than zero.")
        else:
            return fee


# Asks for a whole number of players from 4 to 10, repeating until valid or cancelled.
def ask_number_of_players():
    """Ask for a whole number of players from 4 to 10. Returns None if cancelled."""
    while True:
        answer = input("Number of players (4-10, q to cancel): ").strip()
        # Cancels the setup if the user typed q.
        if answer.lower() == "q":
            return None
        # Accepts the answer only if it is a whole number within the allowed range.
        if answer.isdigit() and MIN_PLAYERS <= int(answer) <= MAX_PLAYERS:
            return int(answer)
        print("Please enter a whole number from 4 to 10.")


# Checks whether one member can join the league and returns the reason if they can't.
def check_player(number, members, level, fee, already_chosen):
    """Return None if the member can join, or a message explaining why not."""
    # Rejects a number that isn't a member.
    if number not in members:
        return "No member with that number."
    # Rejects a member who has already been picked for this league.
    if number in already_chosen:
        return "That member is already in this league."
    member = members[number]
    # Rejects a member who is already in a league, since they can only be in one.
    if member["League"] == "Yes":
        return "That member is already in another league."
    # Rejects a member whose skill level isn't allowed in this league.
    if not skill_ok(member["Skill Level"], level):
        return "That member's skill level isn't allowed in this league."
    # Rejects a member who can't afford the entry fee (credit is text in the CSV, so it is turned into a number first).
    if float(member["Credit"]) < fee:
        return "That member doesn't have enough credit (£" + format(float(member["Credit"]), ".2f") + ")."
    return None


# Counts how many members could join a league with this level and fee.
def count_eligible(members, level, fee):
    """Count the members who could join a league with this level and entry fee."""
    count = 0
    # Goes through every member and adds one for each who passes all the checks.
    for number in members:
        if check_player(number, members, level, fee, []) is None:
            count += 1
    return count


# Asks for membership numbers until the league is full, without taking any money yet.
def collect_players(members, level, fee, number_of_players):
    """Return a list of membership numbers, or None if cancelled."""
    chosen = []
    # Keeps asking until the league has the right number of players.
    while len(chosen) < number_of_players:
        print("Player", len(chosen) + 1, "of", number_of_players)
        answer = input("Membership number (q to cancel): ").strip()
        # Cancels the setup if the user typed q.
        if answer.lower() == "q":
            return None
        # Asks again if the answer isn't a whole number.
        if not answer.isdigit():
            print("Please enter a membership number.")
            continue
        number = int(answer)
        problem = check_player(number, members, level, fee, chosen)
        # Shows the reason if the member is rejected, and otherwise adds them to the league.
        if problem is not None:
            print(problem)
        else:
            chosen.append(number)
            name = members[number]["First Name"] + " " + members[number]["Surname"]
            print("Added", name)
    return chosen


# Builds a timetable where everyone plays everyone once, using the "circle method".
def make_fixtures(players):
    """Return a list of rounds; each round is a list of (player, player) matches.
    Example for players [1, 10, 11, 16]:
        [[(1, 16), (10, 11)], [(1, 11), (16, 10)], [(1, 10), (11, 16)]]"""
    order = list(players)
    # Adds a dummy player (None) if the number is odd, so whoever is paired with it sits out that round.
    if len(order) % 2 == 1:
        order.append(None)
    n = len(order)
    rounds = []
    # Builds one round per pass, since n players need n - 1 rounds to all meet once.
    for _ in range(n - 1):
        matches = []
        # Pairs the first player with the last, the second with the second last, and so on.
        for i in range(n // 2):
            first = order[i]
            second = order[n - 1 - i]
            # Skips the pairing that involves the dummy player.
            if first is not None and second is not None:
                matches.append((first, second))
        rounds.append(matches)
        # Keeps the first player fixed and rotates everyone else by one place for the next round.
        order = [order[0]] + [order[-1]] + order[1:-1]
    return rounds


# Prints every round of a league's fixtures using the players' names.
def show_fixtures(league_name, fixtures, members):
    """Print every round of fixtures for a league, using the players' names."""
    print("\nFixtures for", league_name)
    # Goes through the rounds in order, numbering them from 1.
    for round_number in range(len(fixtures)):
        print("Round", round_number + 1)
        # Looks up each pair's names and prints the match.
        for first, second in fixtures[round_number]:
            name1 = members[first]["First Name"] + " " + members[first]["Surname"]
            name2 = members[second]["First Name"] + " " + members[second]["Surname"]
            print("  ", name1, "v", name2)


# Runs the whole league setup in memory and returns True if a league was created.
def create_league(members, leagues):
    """Set up a new league. Returns False and changes nothing if the user cancels."""
    print("\n--- Create a new league ---")

    # Asks for the league's name.
    name = ask_league_name(leagues)
    if name is None:
        return False

    # Asks for the level and fee, repeating until enough members qualify for a league.
    while True:
        level = ask_league_level()
        if level is None:
            return False
        fee = ask_entry_fee()
        if fee is None:
            return False

        eligible = count_eligible(members, level, fee)
        # Moves on once there are enough eligible members, and otherwise explains the problem.
        if eligible >= MIN_PLAYERS:
            break
        print("There aren't enough players to meet the criteria above.")
        print("Only", eligible, "member(s) qualify, and a league needs at least", str(MIN_PLAYERS) + ".")
        print("Please choose a different level or entry fee, or type q to cancel.\n")

    # Asks for the number of players, repeating until it is no more than the eligible members.
    while True:
        number_of_players = ask_number_of_players()
        if number_of_players is None:
            return False
        if number_of_players <= eligible:
            break
        print("There aren't enough players to meet the criteria above.")
        print("Only", eligible, "member(s) qualify. Please choose a smaller number.")

    # Asks for the players themselves, checking each one as they are entered.
    players = collect_players(members, level, fee, number_of_players)
    if players is None:
        return False

    # Shows the league details and the prize split so the user can review them.
    pot = fee * len(players)
    print("\nLeague:", name, "| Level:", level, "| Entry fee: £" + format(fee, ".2f"))
    print("Players:")
    for number in players:
        print("  ", number, members[number]["First Name"], members[number]["Surname"])
    print("Prize pot: £" + format(pot, ".2f"))
    print("  1st place (50%): £" + format(pot * 0.50, ".2f"))
    print("  2nd place (35%): £" + format(pot * 0.35, ".2f"))
    print("  3rd place (15%): £" + format(pot * 0.15, ".2f"))

    # Asks the user to confirm, and cancels without taking any money if they don't.
    confirm = input("Create this league? (y/n): ").strip().lower()
    if confirm != "y":
        print("League cancelled. No fees have been taken.")
        return False

    # Takes the entry fee from each player's credit and marks them as being in a league.
    print("\nEntry fees taken:")
    for number in players:
        old_credit = float(members[number]["Credit"])
        members[number]["Credit"] = round(old_credit - fee, 2)
        members[number]["League"] = "Yes"
        print("  ", members[number]["First Name"], members[number]["Surname"],
              "- credit £" + format(old_credit, ".2f"), "->", "£" + format(members[number]["Credit"], ".2f"),
              "(now in league:", name + ")")

    # Gives the league the next free ID and stores it in the same layout as the league CSV
    # ("Players" is the member IDs joined by ";", and "Status" is "Active" until the league finishes).
    league_id = max(leagues, default=0) + 1
    leagues[league_id] = {
        "Name": name,
        "Skill Level": level,
        "Entry Fee": fee,
        "Players": ";".join(str(number) for number in players),
        "Status": "Active"
    }

    # Confirms the league was created and shows its fixtures (view_fixtures() rebuilds the same schedule from the saved players).
    fixtures = make_fixtures(players)
    print("\nLeague", name, "created with ID", league_id, "and", len(fixtures), "rounds of fixtures.")
    show_fixtures(name, fixtures, members)
    return True


# Menu option: loads the data files, runs the league setup, and saves both files if a league was created.
def add_league():
    members = csv_to_dictionary("membership data.csv")
    leagues = csv_to_dictionary("league data.csv")
    # Stops if either file couldn't be read, since csv_to_dictionary() has already printed the reason.
    if members is None or leagues is None:
        print("The data files could not be read, so no league was created.")
        return
    # Saves the changed league and member data only when the user completed the setup.
    if create_league(members, leagues):
        dictionary_to_csv("league data.csv", leagues, csv_headers("league data.csv"))
        dictionary_to_csv("membership data.csv", members, csv_headers("membership data.csv"))
        print("League and membership data saved.")


# Menu option: shows a league's match timetable, rebuilt from the players saved for it.
def view_fixtures():
    leagues = csv_to_dictionary("league data.csv")
    members = csv_to_dictionary("membership data.csv")
    # Stops if either file couldn't be read, since csv_to_dictionary() has already printed the reason.
    if members is None or leagues is None:
        print("The data files could not be read.")
        return
    # Stops if there are no leagues to show.
    if not leagues:
        print("No leagues available")
        return

    # Lists the leagues so the user can see which IDs to choose from.
    print("\nLeagues")
    for league_id in leagues:
        print(league_id, "-", leagues[league_id]["Name"], "(" + leagues[league_id]["Status"] + ")")

    # Asks which league to show, repeating until the ID exists.
    league_id = input_with_options("Select League ID: ", list(leagues.keys()), "Please enter an ID from the list above")

    # Turns the saved text "1;5;10;11" back into the list [1, 5, 10, 11].
    players = [int(player) for player in leagues[league_id]["Players"].split(";")]

    # Rebuilds the timetable and prints it using the players' names.
    show_fixtures(leagues[league_id]["Name"], make_fixtures(players), members)


# Running the league
def run_tournament():
    print("Tournament")

    # Loading the leagues and tournaments data 
    leagues = csv_to_dictionary("league data.csv")
    tournaments = csv_to_dictionary("tournament data.csv")
    members = csv_to_dictionary("membership data.csv")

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
        league_id = int(input("\nEnter a league ID (0 to cancel): "))
        if league_id == 0:
            return
        elif league_id not in leagues:
            print("\nLeague ID doesnt exist")
        elif leagues[league_id]["Status"] != "Active":         # If the league ID exists but the league is not active
            print("\nThis league is not active")
        else:
            print("\n League selected")
            valid_league = True      
    # Grabs players from the league that got selected
    selected_league = leagues[league_id]        # Get the league selected by the user
    players_ids = selected_league["Players"]      # Get the players IDs as a string
    players = players_ids.split(";")             # Separate the IDs using ; to make a list

    # Change player IDs into integers
    for i in range(len(players)):                 # Go through each position in the list
        players[i] = int(players[i])          

    # Generate fixtures
    fixtures = make_fixtures(players)              # Generate and store all rounds and matches

    # Select the first round
    round_number = 1 

    # Get match IDs from tournament data
    match_ids = list(tournaments.keys())

    i = 0

    # Check all the matches that have already been played
    while i < len(match_ids):
        match_id = match_ids[i]          # Get the match ID
        match = tournaments[match_id]    # Get the match information

        # Check if the match belongs to the selected league
        if int(match["League ID"]) == league_id:

            # Check if this round has already been played
            if int(match["Round"]) >= round_number:
                round_number = int(match["Round"]) + 1

        i = i + 1  # Move to the next registered match

    # Check if the league has finished
    if round_number > len(fixtures):
        print("\nAll rounds have been completed")
        print()
        league_table(players, tournaments, league_id)      # Show Final league table 
        return

    current_round = fixtures[round_number - 1]     # Get the matches from the selected round

    print("\nRound", round_number)
    
    # Shows matches of the current round
    i = 0                                    
    while i < len(current_round):              # Continue until all matches are displayed
        player_1 = current_round[i][0]         
        player_2 = current_round[i][1]     
        # Name of each player using ID
        name_1 = members[player_1]["First Name"] + " " + members[player_1]["Surname"]
        name_2 = members[player_2]["First Name"] + " " + members[player_2]["Surname"]
        print("    " , name_1, "vs", name_2)      # Showing the matches

        # Ask for both scores and check if they are valid
        score_1, score_2 = validate_scores()

        # We create a match ID so we can save the info by using max() and adding 1 at the end 
        match_id = max(tournaments, default = 0) + 1

        # Store the match information using its unique ID
        tournaments[match_id] = {
        "League ID": league_id,
        "Round": round_number,
        "Player 1": player_1,
        "Player 2": player_2,
        "Score 1": score_1, 
        "Score 2": score_2}
        
        i = i + 1                       # Move to the next match

    # Gets column names from the tournament csv
    headers = csv_headers("tournament data.csv")
    # Save the results into the csv
    dictionary_to_csv("tournament data.csv", tournaments, headers)
    # Getting ranking and stats after rounds
    ranking, table = league_table(players, tournaments, league_id)

    # Check if it is the last round
    if round_number == len(fixtures):
        final_round(league_id, leagues, members, ranking, table)

# Validation of scores
def validate_scores():
    valid_score = False  #Starts at False because we haven't checked it 
    # info for the inputs 
    print("\nPlease enter whole number from 0 and 30. ")
    
    # Entering scores
    while valid_score == False:
        score_1 = int(input("\nEnter score of Player 1: "))
        score_2 = int(input("Enter score of Player 2: "))

        # Validation of the scores
        if score_1 < 0 or score_2 < 0:
            print("\nPlease enter a valid score")
        elif score_1 > 30 or score_2 > 30:
            print("\nScores cant be over 30")
        elif score_1 == 30 and score_2 == 30:
            print("\nThe game ended in a tie")
            valid_score = True
        elif score_1 == 21 and score_2 <= 19:         # normal win 21 vs 19 (or less)
            print("\nPlayer 1 won")
            valid_score = True
        elif score_1 <= 19 and score_2 == 21:         # normal win 19 (or less) vs 21
            print("\nPlayer 2 won")
            valid_score = True
        elif score_1 > 21 and score_1 - score_2 == 2:        # Checks if player 1 won in overtime
            print("\nPlayer 1 won")
            valid_score = True
        elif score_2 > 21 and score_2 - score_1 == 2:        # Checks if player 2 won in overtime
            print("\nPlayer 2 won")
            valid_score = True
        else:
            print("\nThis scores are not valid, please try again ")
    return score_1, score_2                                #Returns the scores after they are valid
    
# League table 
def league_table(players, tournaments, league_id):        
    table = {}           # Place to store players stats

    i = 0         # Start with the first player

    # Create a record for each player in the league
    while i < len(players):
        player_id = players[i]       # Current players ID

        # Set all the players stats to zero
        table[player_id] = {
            "Wins": 0,          
            "Draws": 0,        
            "Losses": 0,        
            "Scored": 0,        
            "Conceded": 0,      
            "Difference": 0,    
            "Points": 0}

        i = i + 1              # Next player
    
    # Registered match IDs
    match_ids = list(tournaments.keys())

    i = 0             # Match 1
    # Go through all the registered matches
    while i < len(match_ids):
        match_id = match_ids[i]          # Current match ID
        match = tournaments[match_id]    # Match info

        # Checking if match belongs to selected league
        if int(match["League ID"]) == league_id:
            player_1 = int(match["Player 1"])  # Get Player 1 ID
            player_2 = int(match["Player 2"])  # Get Player 2 ID
            score_1 = int(match["Score 1"])    # Get Player 1 score
            score_2 = int(match["Score 2"])    # Get Player 2 score
            # Points scored and conceded - > Player 1
            table[player_1]["Scored"] += score_1
            table[player_1]["Conceded"] += score_2
            # Points scored and conceded -> Player 2
            table[player_2]["Scored"] += score_2
            table[player_2]["Conceded"] += score_1

            # Player 1 won the match
            if score_1 > score_2:
                table[player_1]["Wins"] += 1
                table[player_2]["Losses"] += 1
                table[player_1]["Points"] += 2
            # Player 2 won the match
            elif score_2 > score_1:
                table[player_2]["Wins"] += 1
                table[player_1]["Losses"] += 1
                table[player_2]["Points"] += 2
            # Ended in a draw
            else:
                table[player_1]["Draws"] += 1
                table[player_2]["Draws"] += 1
                table[player_1]["Points"] += 1
                table[player_2]["Points"] += 1
                
        i = i + 1  # Move to the next match

    # Point difference
    i = 0
    while i < len(players):
        player_id = players[i]              # Getting players ID
        scored = table[player_id]["Scored"]        
        conceded = table[player_id]["Conceded"]    
        table[player_id]["Difference"] = scored - conceded

        i = i + 1  # Move to the next player
        
    # Create a list, sort the league table
    ranking = list(table.keys())
    
    # Sort players, league points
    swapped = True

    while swapped == True:
        swapped = False  # We assume that the players need no change
        i = 0

        # Compare
        while i < len(ranking) - 1:
            player_1 = ranking[i]       # Current player
            player_2 = ranking[i + 1]   # Next player

            # Check if the second player has more points
            if table[player_1]["Points"] < table[player_2]["Points"]:
                # Exchange their positions
                ranking[i] = player_2
                ranking[i + 1] = player_1
                swapped = True  # Another comparison round is needed
            # Same points
            elif table[player_1]["Points"] == table[player_2]["Points"]:
                # Highest difference
                if table[player_1]["Difference"] < table[player_2]["Difference"]:
                    ranking[i] = player_2
                    ranking[i + 1] = player_1
                    swapped = True
            # Check if both players have the same point difference
                elif table[player_1]["Difference"] == table[player_2]["Difference"]:
                    # Who scored more points
                    if table[player_1]["Scored"] < table[player_2]["Scored"]:
                        ranking[i] = player_2
                        ranking[i + 1] = player_1
                        swapped = True
                    
            i = i + 1  # Move to next
        
    #Creating the Final table
    # Load membership data
    members = csv_to_dictionary("membership data.csv")

    # Display the league table title
    print("\n")
    print("\n")
    print("                       LEAGUE TABLE")
    print("\n")
    print("Pos\tPlayer\t\tW\tD\tL\tPF\tPA\tDiff\tPts")
    print("---------------------------------------------------------------------------")

    i = 0  
    
    # Display each player according to their ranking
    while i < len(ranking):
        player_id = ranking[i]  
        position = i + 1      
     
        name = members[player_id]["First Name"] + " " + members[player_id]["Surname"]     # Full name gets 
        # Get players stats
        wins = table[player_id]["Wins"]
        draws = table[player_id]["Draws"]
        losses = table[player_id]["Losses"]
        scored = table[player_id]["Scored"]
        conceded = table[player_id]["Conceded"]
        difference = table[player_id]["Difference"]
        points = table[player_id]["Points"]

        # Table info 
        print(position, name, wins, draws, losses, scored, conceded, difference, points, sep="\t")
        i = i + 1  # Move to the next player

    print("---------------------------------------------------------------------------")
    print("If League not finished, run tournament again")
    return ranking, table

# Final Round
def final_round(league_id, leagues, members, ranking, table):
    league = leagues[league_id]            # Get the league we want
    if league["Status"] != "Active":          # Prevents double prize
        return
   
    # Calculate prize 
    fee = float(league["Entry Fee"])
    pot = round(fee * len(ranking), 2)
    # Calculate for first, second and third place 
    first = round(pot * 0.50, 2)
    second = round(pot * 0.35, 2)
    third = round(pot - first - second, 2)
    results = {}           # Store results
    position = 1         # Start with winner

    # Go through all the players in ranking order
    for player_id in ranking:
        member = members[player_id]            # Gets the players info
        # Giving prizes
        if position == 1:
            prize = first
        elif position == 2:
            prize = second
        elif position == 3:
            prize = third
        else:
            prize = 0
            
        # Add the prize to players credits
        member["Credit"] = round(float(member["Credit"]) + prize, 2)
        # Players can join other leagues now
        member["League"] = "No"
        # Copy players stats
        row = table[player_id].copy()
        # Add players info and prizes
        row["Player ID"] = player_id
        row["Name"] = member["First Name"] + " " + member["Surname"]
        row["Prize"] = prize
        # Store results with players position
        results[position] = row
        position = position + 1            #Next position
        
    # Create different CSV files for each league
    filename = "final_league_" + str(league_id) + ".csv"
    # Column names for the final league table
    headers = ["Position", "Player ID", "Name", "Wins", "Draws", "Losses",
               "Scored", "Conceded", "Difference", "Points", "Prize"]

    # Save the final league table
    dictionary_to_csv(filename, results, headers)
    
    # Change league status
    league["Status"] = "Finished"
    # Save updated membership and league data
    dictionary_to_csv("membership data.csv", members, csv_headers("membership data.csv"))
    dictionary_to_csv("league data.csv", leagues, csv_headers("league data.csv"))
    print("\nLeague finished")

# Analysis
def view_expired():
    # List all inactive leagues, which should contain histories
    leagues = csv_to_dictionary("league data.csv")
    found = False
    for league_id, league in leagues.items():
        if league["Status"] == "Finished":
            print(f"League ID: {league_id} - League Name: {league['Name']}")
            found = True
    if not found:
        print("No inactive leagues found. Run a league to see histories")

def view_history_specific():
    # Allow a user to explore the history of a given league
    leagues = csv_to_dictionary("league data.csv")
    tournaments = csv_to_dictionary("tournament data.csv")

    # Finished contains league data on leagues which are no longer active, which are the only ones with histories
    finished = {}
    for league_id in leagues:
        if leagues[league_id]["Status"] == "Finished":
            finished[leagues[league_id]["Name"]] = league_id
    league_name = select("Select a league", list(finished.keys()))
    if league_name is None:
        return
    league_id = finished[league_name]

    # Piggyback final round for its league tournament data
    final = csv_to_dictionary("final_league_" + str(league_id) + ".csv")
    names = {}
    for position in final:
        names[final[position]["Player ID"]] = final[position]["Name"]

    # This league's matches, and how many rounds it had
    matches = []
    options = {"Full table": 0}
    for match_id in tournaments:
        if tournaments[match_id]["League ID"] == str(league_id):
            matches.append(tournaments[match_id])
            options["Round " + tournaments[match_id]["Round"]] = int(tournaments[match_id]["Round"])

    # Allow a user to view either the full tournament, or a given tournament
    while True:
        choice = select(league_name, list(options.keys()), "Back")
        if choice is None:
            return
        round_number = options[choice]

        # Print Tables, either for round or full tournament
        if round_number == 0:
            title = "Full table"
            ranking = list(final.keys())
            table = final
        else:
            title = "Table after " + choice
            print("\n" + choice + " results")
            table = {}
            for player in names:
                table[player] = {"Name": names[player], "Wins": 0, "Draws": 0, "Losses": 0, "Scored": 0, "Conceded": 0, "Difference": 0, "Points": 0}
            for match in matches:
                if int(match["Round"]) <= round_number:
                    score_1 = int(match["Score 1"])
                    score_2 = int(match["Score 2"])
                    if int(match["Round"]) == round_number:
                        print(names[match["Player 1"]], score_1, "-", score_2, names[match["Player 2"]])
                    for player, scored, conceded in [(match["Player 1"], score_1, score_2), (match["Player 2"], score_2, score_1)]:
                        table[player]["Scored"] += scored
                        table[player]["Conceded"] += conceded
                        table[player]["Difference"] += scored - conceded
                        if scored > conceded:
                            table[player]["Wins"] += 1
                            table[player]["Points"] += 2
                        elif scored == conceded:
                            table[player]["Draws"] += 1
                            table[player]["Points"] += 1
                        else:
                            table[player]["Losses"] += 1
            standings = []
            for player in names:
                standings.append((table[player]["Points"], table[player]["Difference"], player))
            standings.sort(reverse=True)
            ranking = [row[2] for row in standings]

        # Give table as tournament eventually would output, again
        print("\n" + title)
        print("Pos", "Name", "W", "D", "L", "Scored", "Conceded", "Diff", "Pts", sep="\t")
        for position in range(len(ranking)):
            row = table[ranking[position]]
            print(position + 1, row["Name"], row["Wins"], row["Draws"], row["Losses"], row["Scored"], row["Conceded"], row["Difference"], row["Points"], sep="\t")
        print("---------------------------------------------------------------------------")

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
        "View Fixtures": view_fixtures},
    "Historic Data": {
        "List Complete Leagues": view_expired,
        "View History": view_history_specific}},
    top_level=True)
