
from validator import email_validator, strong_password


def signup(email: str, password: str) -> dict[str, bool | list[str]]:

    errors : list[str] = []

    if not email_validator(email):
        errors.append("Invalid email format.")

    if not strong_password(password):
        errors.append("Password must be at least 8 characters long, contain at least one uppercase letter, one digit, and one special character.")

    return{
        "ok" :not errors,
        "errors" : errors
    }

def main() -> None:
      email = input("Enter email: ")
      password = input("Enter password: ")

      print(signup(email, password))

if __name__ == "__main__":
    main()
