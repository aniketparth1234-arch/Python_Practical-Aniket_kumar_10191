# Name: Aniket Kumar
# ERP: RU-25-10191
# Unit: 1
# Question: 1.2 - Text Forensics & Password Policy Auditor

import re


def char_breakdown(text):
    upper = lower = digits = spaces = special = 0
    for ch in text:
        if ch.isupper():
            upper += 1
        elif ch.islower():
            lower += 1
        elif ch.isdigit():
            digits += 1
        elif ch.isspace():
            spaces += 1
        else:
            special += 1
    return upper, lower, digits, special, spaces


def mask_sensitive(text):
    """Mask emails (keep first char + domain) and 10-digit phone numbers."""
    def mask_email(m):
        user, domain = m.group(0).split("@")
        return user[0] + "*" * (len(user) - 1) + "@" + domain

    text = re.sub(r"[\w.+-]+@[\w-]+\.[\w.]+", mask_email, text)
    text = re.sub(r"\b\d{10}\b", lambda m: m.group(0)[:2] + "*" * 6 + m.group(0)[-2:], text)
    return text


def password_strength(pwd):
    rules = {
        "Length >= 10": len(pwd) >= 10,
        "Has upper AND lower case": any(c.isupper() for c in pwd) and any(c.islower() for c in pwd),
        "Has a digit": any(c.isdigit() for c in pwd),
        "Has a symbol": any(not c.isalnum() and not c.isspace() for c in pwd),
        "No spaces": " " not in pwd,
    }
    score = sum(rules.values())
    return score, rules


def main():
    paragraph = input("Enter a multi-word paragraph: ").strip()
    password = input("Enter a candidate password: ")

    words = [w.strip(".,!?;:\"'()").lower() for w in paragraph.split()]
    words = [w for w in words if w]
    sentences = [s for s in re.split(r"[.!?]+", paragraph) if s.strip()]

    print("\n" + "=" * 50)
    print("TEXT FORENSICS REPORT")
    print("=" * 50)
    print(f"Word count     : {len(words)}")
    print(f"Sentence count : {len(sentences)}")

    up, lo, dg, sp, ws = char_breakdown(paragraph)
    print("\nCharacter breakdown:")
    print(f"  Uppercase: {up} | Lowercase: {lo} | Digits: {dg} | Special: {sp} | Spaces: {ws}")

    palins = sorted({w for w in words if len(w) > 1 and w == w[::-1]})
    print("\nPalindrome words :", palins if palins else "None")
    print("Reversed words   :", " ".join(w[::-1] for w in paragraph.split()))
    print("Reversed text    :", paragraph[::-1])
    print("Masked preview   :", mask_sensitive(paragraph))

    score, rules = password_strength(password)
    print("\n" + "-" * 50)
    print("PASSWORD POLICY AUDIT")
    print("-" * 50)
    for rule, ok in rules.items():
        print(f"  [{'PASS' if ok else 'FAIL'}] {rule}")
    label = ["Very Weak", "Very Weak", "Weak", "Fair", "Strong", "Very Strong"][score]
    print(f"Strength score: {score}/5 ({label})")


if __name__ == "__main__":
    main()
