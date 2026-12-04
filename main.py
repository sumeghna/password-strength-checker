from checker import rate_password, get_feedback

def main():
    password = input("Enter a password to check: ")
    rating = rate_password(password)
    print(f"Strength: {rating}")

    tips = get_feedback(password)
    for tip in tips:
        print("- " + tip)

if __name__ == "__main__":
    main()