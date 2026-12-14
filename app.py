from flask import Flask, render_template, request, redirect
from stack import Stack

app = Flask(__name__, template_folder=".")

garage = Stack(capacity=10)
history = {}  # arrivals and departures per plate
log = []      # every movement, in order
message = ""


def arrive(plate):
    if garage.is_full():
        return f"Garage is full! Car {plate} cannot enter."
    if plate in garage.display():
        return f"Car {plate} is already inside."
    garage.push(plate)
    history.setdefault(plate, {"arrivals": 0, "departures": 0})
    history[plate]["arrivals"] += 1
    log.append(f"{plate} arrived")
    return f"Car {plate} parked."


def depart(plate):
    if plate not in garage.display():
        return f"Car {plate} is not in the garage."
    temp = Stack(capacity=10)

    # move out every car in front of the departing one
    while garage.peek() != plate:
        car = garage.pop()
        temp.push(car)
        history[car]["departures"] += 1
        log.append(f"{car} moved out to let {plate} leave")

    garage.pop()
    history[plate]["departures"] += 1
    log.append(f"{plate} departed")
    moved = temp.size()

    # put them back in their original order
    while not temp.is_empty():
        car = temp.pop()
        garage.push(car)
        history[car]["arrivals"] += 1
        log.append(f"{car} returned")

    return f"Car {plate} departed. Cars moved out and back: {moved}."


@app.route("/", methods=["GET", "POST"])
def home():
    global message
    if request.method == "POST":
        plate = request.form.get("plate", "").strip().upper()
        if not plate:
            message = "Enter a plate number."
        elif request.form.get("action") == "a":
            message = arrive(plate)
        else:
            message = depart(plate)
        return redirect("/")
    return render_template("index.html", cars=garage.display(), history=history,
                           log=log, message=message)


if __name__ == "__main__":
    app.run(debug=True, threaded=False)
