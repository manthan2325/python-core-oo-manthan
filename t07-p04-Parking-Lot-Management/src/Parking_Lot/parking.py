

"""
Problem: Parking Lot Management
Author: Manthan Hanchate

Manage parking slots, issue tickets, and calculate
parking fees when vehicles leave.
"""

class LotfullError(Exception):
    pass

class InvalidTicketError(Exception):
    pass


class ParkingLot:

    RATE_PER_HOUR = 30

    def __init__(self,capacity):
        self.capacity = capacity
        self.parked_cars = {}
        self.next_ticket_id = 1


    def park(self,plate):

        if len(self.parked_cars) >= self.capacity:
            raise LotfullError("Parking lot is full")

        ticket_id  = self.next_ticket_id

        self.parked_cars[ticket_id]  = plate

        self.next_ticket_id += 1

        return ticket_id

    def remove(self,ticket_id,hours):

        if ticket_id not in self.parked_cars:
            raise InvalidTicketError("Invalid ticket ID")

        fee = hours * self.RATE_PER_HOUR

        del self.parked_cars[ticket_id]

        return fee

    @property
    def available_spots(self):
        return self.capacity - len(self.parked_cars)

    


