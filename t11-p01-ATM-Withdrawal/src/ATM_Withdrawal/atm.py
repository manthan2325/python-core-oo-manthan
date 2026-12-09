"""Handle withdrawal input without interrupting the ATM session."""


def atm_withdraw(balance: int, user_input: str) -> str:
    try:
        amount = int(user_input)
    except ValueError:
        return "Please enter a valid number"
    else:
        if amount <= 0:
            return "Please enter a positive amount"
        if amount > balance:
            return f"Insufficient funds. Balance: {balance}"
        return f"Dispensed {amount}. Balance: {balance - amount}"


if __name__ == "__main__":
    for user_input in ("500", "abc", "2500"):
        print(atm_withdraw(2000, user_input))
