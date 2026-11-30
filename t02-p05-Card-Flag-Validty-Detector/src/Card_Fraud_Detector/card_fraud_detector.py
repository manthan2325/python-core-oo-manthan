from collections import deque

transactions = [
    ('T1', 'C1', 'D1', 0),
    ('T2', 'C1', 'D1', 10),
    ('T3', 'C1', 'D1', 20),
    ('T4', 'C1', 'D1', 30),
    ('T5', 'C2', 'D1', 35),
    ('T6', 'C2', 'D2', 100),
    ('T7', 'C2', 'D3', 200)
]

def detect_fraud(transactions):

    velocity_windows = {}
    device_windows = {}

    flagged = set()
    alerts = []

    for txn_id, card, device, timestamp in transactions:

        if card not in velocity_windows:
            velocity_windows[card] = deque()

        if card not in device_windows:
            device_windows[card] = deque()

        # Rule 1: Velocity detection
        velocity_q = velocity_windows[card]

        while velocity_q and timestamp - velocity_q[0] > 60:
            velocity_q.popleft()

        velocity_q.append(timestamp)

        if len(velocity_q) > 3 and (card, 'VELOCITY') not in flagged:
            alerts.append((txn_id, 'VELOCITY'))
            flagged.add((card, 'VELOCITY'))

        # Rule 2: Device hopping detection
        device_q = device_windows[card]

        while device_q and timestamp - device_q[0][0] > 600:
            device_q.popleft()

        device_q.append((timestamp, device))

        distinct_devices = set()

        for t, d in device_q:
            distinct_devices.add(d)

        if len(distinct_devices) >= 3 and (card, 'DEVICE_HOPPING') not in flagged:
            alerts.append((txn_id, 'DEVICE_HOPPING'))
            flagged.add((card, 'DEVICE_HOPPING'))

    return alerts


result = detect_fraud(transactions)

print(result)