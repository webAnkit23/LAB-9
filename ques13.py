def increase_5_percent(func):
    def wrapper(*args, **kwargs):
        original_price = func(*args, **kwargs)
        increased_price = original_price * 1.05  # Increase by 5%
        return increased_price
    return wrapper


@increase_5_percent
def get_price():
    return 100  

print(get_price())   
