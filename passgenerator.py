import random
import string

def generate_password(length=12, use_uppercase=True, use_numbers=True, use_symbols=True):
    """Generate a secure random password."""
    characters = list(string.ascii_lowercase)
    
    if use_uppercase:
        characters.extend(string.ascii_uppercase)
    if use_numbers:
        characters.extend(string.digits)
    if use_symbols:
        characters.extend(string.punctuation)

    # Ensure password includes at least one character of each selected type
    password = []
    if use_uppercase:
        password.append(random.choice(string.ascii_uppercase))
    if use_numbers:
        password.append(random.choice(string.digits))
    if use_symbols:
        password.append(random.choice(string.punctuation))
    
    # Fill remaining length
    while len(password) < length:
        password.append(random.choice(characters))
    
    # Shuffle for randomness
    random.shuffle(password)
    
    return ''.join(password)


def main():
    print("=== PASSWORD GENERATOR ===")
    try:
        length = int(input("Enter desired password length (e.g. 12): "))
    except ValueError:
        print("Invalid input. Using default length 12.")
        length = 12

    use_uppercase = input("Include uppercase letters? (y/n): ").lower() == 'y'
    use_numbers = input("Include numbers? (y/n): ").lower() == 'y'
    use_symbols = input("Include symbols? (y/n): ").lower() == 'y'

    password = generate_password(length, use_uppercase, use_numbers, use_symbols)
    print("\nYour secure password is:\n👉", password)


if __name__ == "__main__":
    main()
