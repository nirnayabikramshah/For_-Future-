import secrets
import string

length=12

word= string.ascii_letters + string.digits + string.punctuation
passwrod=''.join(secrets.choice(word) for _ in range(length))
print("The password Generated is ",passwrod)
    