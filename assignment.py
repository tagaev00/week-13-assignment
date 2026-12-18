import json
from math import ceil
def parse_line(line):
    parts = line.strip().split(",")
    if len(parts) != 2:
        raise ValueError("expected 2 values")

    dish = parts[0].strip().lower()
    portions_text = parts[1].strip()
    if not portions_text.isdigit():
        raise ValueError("portions must be a whole number")

    portions = int(portions_text)
    if portions < 1 or portions > 150:
        raise ValueError("portions must be from 1 to 150")

    row_entry = (dish, portions)
    return row_entry

def trolleys_needed(portions):
    return ceil(portions / 20)

def load_totals(filename):
    try:
        with open(filename) as file:
            totals_map = json.load(file)
        return totals_map
    except FileNotFoundError:
        return {}

tot = load_totals("totals.json")
lns = []
top = True
try:
    with open("today.csv") as fl:
        fl.readline()
        for ln in fl:
            lns.append(ln)
except FileNotFoundError:
    print("File today.csv not found")
    top = False

if top:
    acc, rej, day, err, num = 0, 0, 0, [], 1
    for ln in lns:
        num += 1
        if ln.strip() == "":
            continue
        try:
            dish, qty = parse_line(ln)
            tot[dish] = tot.get(dish, 0) + qty
            day += qty
            acc += 1
        except ValueError as exc:
            rej += 1
            err.append(f"line {num}: {exc}")

    with open("errors.txt", "w") as fl:
        for msg in err:
            fl.write(f"{msg}\n")
    with open("totals.json", "w") as fl:
        json.dump(tot, fl, indent=2)
    with open("history.txt", "a") as fl:
        fl.write(f"{acc} accepted, {rej} rejected, {day} portions\n")

    print(f"Accepted orders: {acc}")
    print(f"Rejected orders: {rej}")
    print(f"Portions today: {day}")
    print(f"Trolleys needed: {trolleys_needed(day)}")
    if len(tot) == 0:
        print("Totals: none")
    else:
        print("Totals:")
        top = ""
        tt = 0
        for dish, val in tot.items():
            print(f"  {dish}: {val}")
            if top == "" or val > tt:
                top = dish
                tt = val
        print(f"Top dish: {top} ({tt} portions)")