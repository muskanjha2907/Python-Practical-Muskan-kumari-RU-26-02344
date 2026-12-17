# Name: MUSKAN KUMARI| Roll No: RU-26-02344 | Unit: 1 | Question: 1.2
import re

paragraph = input("Enter a multi-word paragraph: ")
password = input("Enter a candidate password: ")

# Text Forensics
words = paragraph.split()
sentences = [s for s in re.split(r'[.!?]+', paragraph) if s.strip()]
upper = sum(1 for c in paragraph if c.isupper())
lower = sum(1 for c in paragraph if c.islower())
digits = sum(1 for c in paragraph if c.isdigit())
spaces = sum(1 for c in paragraph if c.isspace())
special = len(paragraph) - (upper + lower + digits + spaces)

clean_words = [w.strip(".,!?;:").lower() for w in words]
palindromes = [w for w in clean_words if len(w) > 1 and w == w[::-1]]
reversed_words = [w[::-1] for w in words]

# Masking emails and 10-digit phone numbers
masked = re.sub(r'(\w{2})\w+(@\w+\.\w+)', r'\1***\2', paragraph)
masked = re.sub(r'\b\d{6}(\d{4})\b', r'******\1', masked)

print("\n--- Text Forensics Report ---")
print(f"Words: {len(words)} | Sentences: {len(sentences)}")
print(f"Upper: {upper}, Lower: {lower}, Digits: {digits}, Spaces: {spaces}, Special: {special}")
print(f"Palindrome Words: {palindromes}")
print(f"Reversed Words: {' '.join(reversed_words)}")
print(f"Masked Preview: {masked}")

# Password Policy Auditor (5 Rules)
rules = {
    "Length >= 10": len(password) >= 10,
    "Mixed Case": any(c.isupper() for c in password) and any(c.islower() for c in password),
    "Contains Digit": any(c.isdigit() for c in password),
    "Contains Symbol": any(not c.isalnum() and not c.isspace() for c in password),
    "No Spaces": not any(c.isspace() for c in password)
}
score = sum(rules.values())

print("\n--- Password Audit ---")
for rule, passed in rules.items():
    print(f"{rule}: {'PASS' if passed else 'FAIL'}")
print(f"Strength Score: {score}/5")