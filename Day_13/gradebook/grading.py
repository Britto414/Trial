from gradebook.parsing import PASS_MARK

def grade(score):
    if score >= 90:
        return "A"
    if score >= PASS_MARK:
        return "B"
    return "F"

def passing(records):
    return [record for record in records if record[1] >= PASS_MARK]
