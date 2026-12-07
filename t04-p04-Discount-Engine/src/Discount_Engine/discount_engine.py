
def percent_off(pct):

    def discount(price):
        discounted_fee = pct/100 * price
        return price - discounted_fee

    return discount

def flat_off(amount):

    def discount(price):
        return price - amount

    return discount

def min_price(floor):

    def discount(price):
        if price < floor:
            return floor
        return price

    return discount

def apply_discount(price,rules):

    for rule in rules:
        price =  rule(price)

    return price


print(apply_discount(2000, [percent_off(10), flat_off(100), min_price(1500)]))
print(apply_discount(550.0, [
    percent_off(10),
    flat_off(100),
    min_price(500)
]))