import json
from math import floor

def parse_line(line):
    parts = line.strip("\n").split(",")
    if len(parts) != 2:
        raise ValueError("expected 2 values")
    name = parts[0].strip()
    hours_text = parts[1].strip()
    if not hours_text.isdigit():
        raise ValueError("hours must be a whole number")
    hours = int(hours_text)
    if hours < 1 or hours > 12:
        raise ValueError("hours must be from 1 to 12")
    return (name, hours)

def meals_earned(hours):
    return floor(hours / 4)

assert meals_earned(9) == 2
assert meals_earned(8) == 2
assert meals_earned(3) == 0

def load_totals(filename):
    try:
        with open(filename, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

assert load_totals("no_such_file.json") == {}

totals = load_totals("totals.json")

lines = []
found = True

try:
    with open("today.csv", "r") as f:
        f.readline()
        for line in f:
            lines.append(line)
except FileNotFoundError:
    print("File today.csv not found")
    found = False

if found:
    accepted = 0
    rejected = 0
    today_hours = 0
    errors = []
    line_number = 2
    for line in lines:
        if line.strip() == "":
            line_number += 1
            continue
        try:
            volunteer, hours = parse_line(line)
            totals[volunteer] = totals.get(volunteer, 0) + hours
            today_hours += hours
            accepted += 1
        except ValueError as error:
            rejected += 1
            errors.append(f"line {line_number}: {error}")
        line_number += 1
    with open("errors.txt", "w") as f:
        for message in errors:
            f.write(message + "\n")
    
    with open("totals.json", "w") as f:
        json.dump(totals, f, indent=2)

    with open("history.txt", "a") as f:
        f.write(f"{accepted} accepted, {rejected} rejected, {today_hours} hours\n")
    print(f"Accepted shifts: {accepted}")
    print(f"Rejected shifts: {rejected}")
    print(f"Hours today: {today_hours}")
    print(f"Free meals earned: {meals_earned(today_hours)}")

    if not totals:
        print("Totals: none")
    else:
        print("Totals:")
        for name, hours in totals.items():
            print(f"  {name}: {hours}")

        top_name = None
        top_hours = -1
        for name, hours in totals.items():
            if hours > top_hours:
                top_name = name
                top_hours = hours
        print(f"Top volunteer: {top_name} ({top_hours} hours)")