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
def rate_password(password):
    if is_common(password):
        return "Very weak"

    total = score_length(password) + score_char_types(password)

    if total <= 1:
        return "Weak"
    elif total <= 3:
        return "Fair"
    elif total <= 5:
        return "Good"
    else:
        return "Strong"
def get_feedback(password):
    tips = []
    if len(password) < 12:
        tips.append("Use 12 or more characters.")
    if not any(c.islower() for c in password):
        tips.append("Add lowercase letters.")
    if not any(c.isupper() for c in password):
        tips.append("Add uppercase letters.")
    if not any(c.isdigit() for c in password):
        tips.append("Add numbers.")
    if not any(not c.isalnum() for c in password):
        tips.append("Add symbols like ! or #.")
    if is_common(password):
        tips.append("This is a very common password. Avoid it.")
    return tips    