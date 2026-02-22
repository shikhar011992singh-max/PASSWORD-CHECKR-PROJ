#CHALLNG--PASSWORD STRNGTH CHCKR TOOL PROJ..

import string
import random
import getpass    #"GETPASS"--FUNC THAT HIDES & USED 4 PASSWORDS...

def check_password_strength(password):
      issues = []
      if len(password) < 8:
            issues.append("too short(minimum 8 characters)")
      if not any(c.islower() for c in password):
            issues.append("missing lower case letter")
      if not any(c.isupper() for c in password):
            issues.append("missing upper case letter")
      if not any(c.isdigit() for c in password):
            issues.append("missing digit ")
      if not any(c in string.punctuation for c in password):
            issues.append("missing a special character")
      return issues  

def generate_strong_password(length=12):
      chars = string.ascii_letters + string.digits + string.punctuation

      return "".join(random.choice(chars) for _ in range(length))        

password = getpass.getpass("enter a password: ")
issues = check_password_strength(password)

if not issues:
      print("strong password! ")
else:
      print("weak password ")
      for issue in issues:
            print(f"- {issue}")

suggestion = generate_strong_password()
print("\n suggesting a strong password")
print(suggestion)