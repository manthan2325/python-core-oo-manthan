
from parking import ParkingLot, LotfullError, InvalidTicketError

lot = ParkingLot(2)

try:
    print(lot.park('TN01AB1234'))
    print(lot.park('TN02CD5678'))

    print(lot.park('TN03EF9999'))

except LotfullError as error:
    print("LotfullError:", error)

fee = lot.remove(1, hours=3)
print(fee)

print(lot.available_spots)