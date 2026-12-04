def score_length(password):
    if len(password)>=12:
        return 2
    elif len(password)>=8:
        return 1
    else:
        return 0