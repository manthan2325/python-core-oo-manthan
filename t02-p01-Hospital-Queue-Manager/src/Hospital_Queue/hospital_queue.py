
def managed_queue(operations):

    waiting =[]
    served = []

    for operation in operations:
        if operation[0]  == "register":
            waiting.append(operation[1])

        elif operation[0] == "emergency":
            waiting.insert(0,operation[1])

        elif operation[0] == "cancel":
            if operation[1] in waiting:
                waiting.remove(operation[1])

        elif operation[0] == "next":
            if waiting:
                served.append(waiting.pop(0))

    return served, waiting

operations = [
    ('register', 'ravi'),
    ('register', 'Meena'),
    ('emergency', 'Kiran'),
    ('next',),
    ('cancel', 'Meena'),
    ('next',)
]

served , waiting = managed_queue(operations)

print("served = ", served)
print("waiting = ", waiting)