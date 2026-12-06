

def convert(amount,from_cur='USD',to_cur='INR',fee_pct=1.5,rates =None):

    if rates == None:
        rates = {
            'USD' : {
                "INR" : 83.0
            }
        }

    rate = rates[from_cur][to_cur]

    converted = amount * rate

    fee = converted * (fee_pct / 100)
    final_amount = converted - fee

    return round(final_amount,2)

print(convert(100))
print(convert(100, fee_pct=1.5))