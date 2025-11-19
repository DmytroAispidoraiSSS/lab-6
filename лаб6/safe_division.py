def safe_division(func):
    def wrapper(a, b):
        if b == 0:
            return None
        return func(a, b)
    return wrapper