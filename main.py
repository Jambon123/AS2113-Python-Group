# Imports & Globals

# Functions
def csv_to_dictionary(directory:str):
    try:
        with open(directory, "r") as file:
            lines = file.read().splitlines()
        headers = lines[0].split(",")
        headersize = len(headers)
        data = {}
        for line in lines[1:]:
            values =  line.split(",")
            id = int(values[0])
            data[id] = {}
            for element in range(1, headersize):
                data[id][headers[element]] = values[element]
        return data
    except Exception as e: print(e)

# Managing Members

# Creating the League


# Running the league


# Final Round


# Historic Data