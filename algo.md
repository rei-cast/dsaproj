START

Create empty parking_stack (Capacity: 10)
Create empty history map

REPEAT:

    Ask for car plate number (or "view" / "exit")

    IF car plate is "exit":
        TERMINATE program

    ELSE IF car plate is "view":
        IF parking_stack is empty:
            Print "Garage is currently empty"
        ELSE:
            Print all cars in parking_stack (from Bottom to Top)
        CONTINUE loop

    Ask for action ("a" for arrival / "d" for departure)

    IF action is "a":
        IF parking_stack size is 10:
            Print "Garage is full"
        ELSE IF car already exists in parking_stack:
            Print "Car is already inside the garage"
        ELSE:
            Push car onto parking_stack
            IF car is not recorded in history:
                Initialize arrival count = 0, departure count = 0
            Increment car's arrival count
            
            Print current parking_stack
            Print car's total arrival and departure counts

    ELSE IF action is "d":
        IF parking_stack is empty:
            Print "Garage is empty"
        ELSE IF top car of parking_stack is NOT the requested car:
            Print "Car cannot depart because another car is blocking it"
        ELSE:
            Pop top car from parking_stack
            Increment car's departure count
            
            Print current parking_stack
            Print car's total arrival and departure counts

    ELSE:
        Print "Invalid action"

END