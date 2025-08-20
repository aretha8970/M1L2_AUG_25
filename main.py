import random
characters= "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
password_length= int(input("panjang password:"))
password = ""
for i in range(password_length):
    password+= random.choice(characters)
print(f"password anda adalah {password}")

