PASS_MARK = 60

def parse_line(raw):
    name, score = raw.split(":")
    return name.strip().title(), int(score)
