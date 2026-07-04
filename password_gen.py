def check_password(password):
    error=[]
    if  len(password) <8:
        error.append("To short")
    if not any(c.isupper() for c in password):
        error.append("Need a upper leter")
    if not any(c.islower() for c in password):
        error.append("Need a lower letter")
    if not any(c.isdigit()for c in password):
        error.append("Need a number")
    if not any(c in "!@#$%^&*" for c in password):
        error.append("Need a special character")
    if len(error) == 0:        # ← check if list is empty
        return "Strong password"
    else:
        return "Weak password"


while True:
    password=input("\n Enter the password or 'q' to ('quit')")
    if password =="quit":
        break
    print(check_password(password))