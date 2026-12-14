from flask import Flask, render_template, request, redirect
from stack import Stack
from dll import Node, DoublyLinkedList

app = Flask(__name__, template_folder=".")

garage, history, log = Stack(capacity=10), {}, []
lot, queue, records = DoublyLinkedList(), DoublyLinkedList(), {}
arrivals = 0
moved = {}  # plate -> space it had before the last sort
steps, play = [], [False]  # frames of the last stack departure
lot_log = []
messages = {"stack": "", "lot": ""}
found = None


def count(book, plate, kind):
    book.setdefault(plate, {"arrivals": 0, "departures": 0})[kind] += 1


def stack_action(action, plate):
    cars = garage.display()
    steps.clear()
    if action == "a":
        if garage.is_full():
            return "Garage is full!"
        if plate in cars:
            return f"Car {plate} is already inside."
        garage.push(plate)
        count(history, plate, "arrivals")
        log.append(f"{plate} arrived")
        return f"Car {plate} parked."
    if plate not in cars:
        return f"Car {plate} is not in the garage."
    temp = Stack(capacity=10)

    def snap(text):
        steps.append({"text": text, "road": garage.display(), "out": temp.display()})

    snap(f"Car {plate} wants to leave.")
    while garage.peek() != plate:
        car = garage.pop()
        temp.push(car)
        count(history, car, "departures")
        log.append(f"{car} moved out")
        snap(f"Pop {car} and push it to the temporary stack.")
    garage.pop()
    count(history, plate, "departures")
    log.append(f"{plate} departed")
    snap(f"Pop {plate}. It leaves the garage.")
    moved = temp.size()
    while not temp.is_empty():
        car = temp.pop()
        garage.push(car)
        count(history, car, "arrivals")
        log.append(f"{car} returned")
        snap(f"Push {car} back into the garage.")
    play[0] = True
    return f"Car {plate} departed. Cars moved out and back: {moved}."


def park(plate, space):
    global arrivals
    arrivals += 1
    lot.append(Node(plate, space, arrivals))
    count(records, plate, "arrivals")
    lot_log.append(f"{plate} parked in space {space + 1}")


def settle():  # park the cars in list order
    moved.clear()
    for i, node in enumerate(lot.forward()):
        if node.space != i:
            moved[node.plate] = node.space
            node.space = i


def lot_action(action, plate):
    global found
    node, waiting = lot.find(plate), queue.find(plate)
    if action == "a":
        if node or waiting:
            return f"Car {plate} is already here."
        used = {n.space for n in lot.forward()}
        free = [i for i in range(10) if i not in used]
        if not free:
            queue.append(Node(plate))  # enqueue
            lot_log.append(f"{plate} joined the waiting line")
            return f"Lot is full. Car {plate} joined the waiting line."
        park(plate, free[0])
        return f"Car {plate} parked in space {free[0] + 1}."
    if action == "s":
        if not node:
            return f"Car {plate} is not parked."
        found = node.space
        steps = [n.plate for n in lot.forward()].index(plate) + 1
        return f"Found {plate} in space {node.space + 1} after checking {steps} node(s)."
    if waiting:
        queue.remove(waiting)
        lot_log.append(f"{plate} left the waiting line")
        return f"Car {plate} left the waiting line."
    if not node:
        return f"Car {plate} is not in the lot."
    space = node.space
    lot.remove(node)
    count(records, plate, "departures")
    lot_log.append(f"{plate} departed from space {space + 1}")
    text = f"Car {plate} left. No other car had to move."
    if queue.head:  # dequeue: first come, first parked
        first = queue.head
        queue.remove(first)
        park(first.plate, space)
        text += f" {first.plate} entered from the waiting line."
    return text


@app.route("/", methods=["GET", "POST"])
@app.route("/<tab>", methods=["GET", "POST"])
def home(tab="stack"):
    global found
    if tab not in ("stack", "lot"):
        return redirect("/")
    if request.method == "POST":
        action = request.form.get("action")
        plate = request.form.get("plate", "").strip().upper()
        found = None
        if action == "sort":
            lot.sort(lambda n: n.plate)
            settle()
            lot_log.append("List sorted by plate")
            messages["lot"] = "Sorted by plate: numbers first, then letters."
        elif action == "order":
            lot.sort(lambda n: n.number)
            settle()
            lot_log.append("List returned to arrival order")
            messages["lot"] = "Back to arrival order."
        elif not plate:
            messages[tab] = "Enter a plate number."
        elif tab == "lot":
            messages[tab] = lot_action(action, plate)
        else:
            messages["stack"] = stack_action(action, plate)
        return redirect(request.path)
    nodes = list(lot.forward())
    shift = {}
    if tab == "lot":
        shift = dict(moved)
        moved.clear()
    animate = tab == "stack" and play[0]
    if animate:
        play[0] = False
    return render_template(
        "index.html", tab=tab, message=messages.get(tab), found=found,
        cars=garage.display(), history=history, log=log,
        nodes=nodes, spaces={n.space: n.plate for n in nodes},
        backward=[n.plate for n in lot.backward()],
        waiting=[n.plate for n in queue.forward()], records=records, lot_log=lot_log, steps=steps, animate=animate, shift=shift)


if __name__ == "__main__":
    app.run(debug=True, threaded=False)