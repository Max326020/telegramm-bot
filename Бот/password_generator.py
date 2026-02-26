import random

def pass_gen(leight):
    sumbols = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
    if leight <= 8:
        leight = 8
    password = ""
    for i in range(leight):
        password += random.choice(sumbols)
    return(password)