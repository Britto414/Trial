try:
    age = int("abc")
except ValueError:
    print("Enter a valid number")
try:
    print([10, 20][5])
except IndexError:
    print("Index does not exist")
def read_scores(file_name):
    try:
        with open(file_name) as file:
            scores = [int(line) for line in file]
    except (FileNotFoundError, ValueError) as error:
        print("Could not read scores:", error)
    else:
        print("Scores:", scores)
    finally:
        print("Read operation finished")

read_scores("scores.txt")
