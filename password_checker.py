"""
Password Strength Checker
Author: Prasanna Kumar
GitHub: https://github.com/kumar3204
Description: A simple tool to check the strength of a password
"""

import re

def check_password_strength(password):
    score = 0
    feedback = []

    # Length check
    if len(password) >= 8:
        score += 1
    else:
        feedback.append("❌ Password should be at least 8 characters long")

    if len(password) >= 12:
        score += 1
    else:
        feedback.append("💡 Use 12+ characters for stronger password")

    # Uppercase check
    if re.search(r'[A-Z]', password):
        score += 1
    else:
        feedback.append("❌ Add at least one UPPERCASE letter (A-Z)")

    # Lowercase check
    if re.search(r'[a-z]', password):
        score += 1
    else:
        feedback.append("❌ Add at least one lowercase letter (a-z)")

    # Digit check
    if re.search(r'\d', password):
        score += 1
    else:
        feedback.append("❌ Add at least one number (0-9)")

    # Special character check
    if re.search(r'[!@#$%^&*(),.?\":{}|<>]', password):
        score += 1
    else:
        feedback.append("❌ Add at least one special character (!@#$%...)")

    # Common passwords check
    common_passwords = ["password", "123456", "password123", "admin", "letmein", "qwerty"]
    if password.lower() in common_passwords:
        score = 0
        feedback.append("🚨 This is a very common password! Change it immediately.")

    # Strength rating
    print("\n" + "="*45)
    print("       🔐 PASSWORD STRENGTH CHECKER")
    print("="*45)
    print(f"Password: {'*' * len(password)}")
    print(f"Length  : {len(password)} characters")
    print("="*45)

    if score <= 2:
        strength = "🔴 WEAK"
    elif score <= 4:
        strength = "🟡 MODERATE"
    elif score == 5:
        strength = "🟢 STRONG"
    else:
        strength = "💪 VERY STRONG"

    print(f"Strength: {strength}  ({score}/6)")
    print("="*45)

    if feedback:
        print("\n📋 Suggestions to improve:")
        for tip in feedback:
            print(f"  {tip}")
    else:
        print("\n✅ Excellent! Your password is very strong.")

    print("="*45 + "\n")

def main():
    print("\n🛡️  Welcome to Password Strength Checker")
    print("   By Prasanna Kumar | github.com/kumar3204\n")

    while True:
        password = input("Enter password to check (or 'quit' to exit): ")
        if password.lower() == 'quit':
            print("\n👋 Goodbye! Stay Secure!")
            break
        check_password_strength(password)

if __name__ == "__main__":
    main()
