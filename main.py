from checker import rate_password

def main():
    password = input("Enter a password to check: ")
    rating = rate_password(password)
    print(f"Strength: {rating}")

if __name__ == "__main__":
    main()