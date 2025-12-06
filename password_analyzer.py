


import math
import re

COMMON_PASSWORDS = [
    "123456", "password", "123456789", "qwerty", "abc123", "letmein",
    "12345678", "111111", "123123", "password1"
]


def calculate_entropy(password: str) -> float:
    charset_size = 0

    if re.search(r"[a-z]", password):
        charset_size += 26
    if re.search(r"[A-Z]", password):
        charset_size += 26
    if re.search(r"[0-9]", password):
        charset_size += 10
    if re.search(r"[^a-zA-Z0-9]", password):
        charset_size += 32  # Approx special chars

    if charset_size == 0:
        return 0

    return round(len(password) * math.log2(charset_size), 2)


def analyze_password(password: str) -> dict:
    score = 0
    feedback = []

    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Use at least 8 characters.")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add uppercase letters.")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add lowercase letters.")

    if re.search(r"[0-9]", password):
        score += 1
    else:
        feedback.append("Include numbers.")

    if re.search(r"[^a-zA-Z0-9]", password):
        score += 1
    else:
        feedback.append("Use at least one special character.")

    if password.lower() in COMMON_PASSWORDS:
        feedback.append("This is a common password. Avoid it!")
        score = max(0, score - 2)

    entropy = calculate_entropy(password)

    strength_levels = {
        0: "Very Weak",
        1: "Weak",
        2: "Moderate",
        3: "Strong",
        4: "Very Strong",
        5: "Excellent"
    }

    return {
        "password": password,
        "score": score,
        "entropy": entropy,
        "strength": strength_levels.get(score, "Unknown"),
        "feedback": feedback
    }


if __name__ == "__main__":
    pwd = input("Enter a password to analyze: ")
    result = analyze_password(pwd)

    print("\n===== Password Analysis =====")
    print(f"Password: {result['password']}")
    print(f"Strength: {result['strength']}")
    print(f"Score: {result['score']} / 5")
    print(f"Entropy: {result['entropy']} bits")

    if result['feedback']:
        print("\nSuggestions:")
        for f in result['feedback']:
            print("-", f)
    else:
        print("\nGreat! Your password is strong.")
