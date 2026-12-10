# Imports & Globals

# Functions
def csv_to_dictionary(directory:str):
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

def dictionary_to_csv(directory:str, data:dict, headers:list):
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
    try:
        with open(directory, "r") as file:
            lines = file.read().splitlines()
        return lines[0].split(",") 
    except Exception as e: print(e)


# Managing Members
dictionary_to_csv("membership data.csv", csv_to_dictionary("membership data.csv"), csv_headers("membership data.csv"))

# Creating the League


# Running the league


# Final Round


# Historic Data