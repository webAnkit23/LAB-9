import random
 
def otp_validator(func):
    def wrapper(user_otp, *args, **kwargs):
        real_otp = func(*args, **kwargs) 
        if user_otp == real_otp:
            print("OTP is valid")
        else:
            print(" OTP is invalid")
    return wrapper


def generate_otp(length=6):
    otp = ''.join([str(random.randint(0, 9)) for _ in range(length)])
    print(f"Generated OTP : {otp}") 
    return otp


@otp_validator
def check_otp(length=6):
    return generate_otp(length)

user_input = input("Enter OTP: ")
check_otp(user_input)
