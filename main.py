# -------------------------Password Strength Checker--------------------------
import re

password = input("Enter your password: ")
strength =0
feedback =[]

#----------------------------password checking--------------------------
if len(password) >=12:
    strength +=2
elif len(password) >=8:
    strength +=1
else:
    feedback.append("Password is too short")

#----------------------common password check----------------------
common_passwords = ["123456", "password", "admin", "qwerty", "letmein", "welcome", "abc123", "111111", "12345678", "iloveyou", "123123", "password1", "1234", "12345", "123456789", "sunshine", "princess", "football", "monkey", "charlie", "aa123456", "donald", "password123", "qwerty123", "1q2w3e4r", "654321", "superman", "1qaz2wsx", "master", "hello", "freedom", "whatever", "qazwsx", "trustno1"]
if password.lower() in common_passwords:
    strength = 0
    feedback.append("Very weak password: common password detected")

#------------------------------- CHECK UPPERCASE ----------------------
if re.search("[A-Z]", password):
    strength +=1
else:
     feedback.append(" UPPERCASE letters are missing add for better security")

#-------------------------------check lowercase------------------------
if re.search(r"[a-z]",password):
    strength +=1
else:
     feedback.append(" lowercase letters are missing add for better security")

#--------------------------------check number--------------------------
if re.search(r"[0-9]",password):
    strength +=1
else:
     feedback.append(" Number (1-9) are missing add for better security")

#-------------------------------check special characters and symbols-------------------------------
if re.search(r"[!@#$%^&*()_+\-?/|.,<>^]",password):
    strength +=1
else:
     feedback.append(" Special characters and symbols are missing add for better security")

#-----------------------Convert to percentage (max score = 6)------------------
percentage = (strength / 6) * 100
#-----------------------Display results----------------------------
print("---Strength found in your password  ---")
print(f"Strength Score: {strength}/6")
#------------------------Convert to percentage---------------------
print(f"Strength Percentage: {percentage:.0f}%")
#-------------------------Final result------------------------------
if percentage <=40:
    print("Weak Password")
elif percentage <=70:
    print("Medium Password")
else:
    print("Strong Password")
#-------------------------Visual Strength Meter-------------------------
bars = int(percentage // 10)
print("Strength Meter: [" + "█" * bars + "-" * (10 - bars) + "]")
print(f"Strength: {percentage:.0f}%")
#-------------------------Show feedback-------------------------
if not feedback:
    print(" Your password is strong. No major issues found ")
else:
    for f in feedback:
        print("-", f)