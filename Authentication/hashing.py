import bcrypt

password="#nick9760"

hashed_password=bcrypt.hashpw(
    password.encode(),
    bcrypt.gensalt()
)


valid=bcrypt.checkpw(
    password.encode(),
    hashed_password
)

print(f"password::${password}\n")
print(f"hashed password::${hashed_password} \n")

if valid:
    print("User Authenticated Successfully \n")
else:
    print("Not a Valid Password\n")