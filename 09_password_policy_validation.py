"""Experiment 9: Password Policy Validation Engine"""

SPECIAL_CHARACTERS = "@#$%!"

def validate_password(password):
    checks = {
        "At least 8 characters": len(password) >= 8,
        "Contains uppercase letter": any(c.isupper() for c in password),
        "Contains lowercase letter": any(c.islower() for c in password),
        "Contains a digit": any(c.isdigit() for c in password),
        "Contains special character (@#$%!)": any(c in SPECIAL_CHARACTERS for c in password),
    }
    return checks

def main():
    password = input("Enter password to validate: ")
    checks = validate_password(password)

    print("\n--- Password Validation ---")
    for description, passed in checks.items():
        print(f"{description}: {'PASS' if passed else 'FAIL'}")

    print("\nPassword is VALID." if all(checks.values()) else "\nPassword is INVALID.")

if __name__ == "__main__":
    main()
