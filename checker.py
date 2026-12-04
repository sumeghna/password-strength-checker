def score_length(password):
    if len(password)>=12:
        return 2
    elif len(password)>=8:
        return 1
    else:
        return 0
def score_char_types(password):
    count = 0
    if any(c.islower() for c in password):
        count += 1
    if any(c.isupper() for c in password):
        count += 1
    if any(c.isdigit() for c in password):
        count += 1
    if any(not c.isalnum() for c in password):
        count += 1
    return count         
COMMON_PASSWORDS = {"password", "123456", "qwerty", "letmein", "admin", "welcome", "password123"}

def is_common(password):
    return password.lower() in COMMON_PASSWORDS