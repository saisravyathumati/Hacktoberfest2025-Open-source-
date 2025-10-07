import re

def password_strength(password: str) -> str:
    score = 0
    if len(password) >= 8: score += 1
    if re.search(r"[A-Z]", password): score += 1
    if re.search(r"[a-z]", password): score += 1
    if re.search(r"[0-9]", password): score += 1
    if re.search(r"[@$!%*#?&]", password): score += 1

    levels = ["Very Weak", "Weak", "Moderate", "Strong", "Very Strong"]
    return f"Password Strength: {levels[score-1]}" if score else "Too Weak"

if __name__ == "__main__":
    password = input("Enter your password: ")
    print(password_strength(password))
