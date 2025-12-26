password = input("Enter Your Password: ")
score = 0

# checking password length
def password_length(password):
    password_length = len(password)
    if password_length < 8:
        return False
    elif password_length >= 8:
        return True
    

# checking if password contain uppercase, lowercase, and digit
def uppercase(password):
    for char in password:
        if char.isupper():
            return True
        
    return False

def lowercase(password):
    for char in password:
        if char.islower():
            return True
    return False

def digit(password):
    for char in password:
        if char.isdigit():
            return True 
    return False

def symbol(password):
    special_chars = "!@#$%&*"
    for char in password:
        if char in special_chars:
            return True
    return False

good_length = password_length(password)
has_upper = uppercase(password)
has_lower = lowercase(password)
has_digit = digit(password)
has_symbol = symbol(password)


# Calculate how many points the password gets 
if good_length == True:
    score  = score + 2
if has_upper == True:
    score = score + 2
if has_lower == True:
    score = score + 2
if has_digit == True:
    score = score + 2
if has_symbol == True:
    score = score + 2


print(score)
# Label for password score
if score <= 3:
    print("You password is Weak")
elif score > 3 and score <= 6:
    print("You password is Moderate")
elif score > 6 and score <=8:
    print("You password is Strong")
elif score > 8 and score <=10:
    print("You password is Very Strong")

if good_length == True and has_upper == True and has_lower == True and has_digit == True and has_symbol == True:
    print("Your password is perfect!")


# Tips for password
if good_length == False:
    print("Make your password longer (at least 8 characters)")
if has_upper == False:
    print("You would need uppercase letters in your password")
if has_lower == False:
    print("You would need lowercase letters in your password")
if has_digit == False:
    print("You would need numbers in your password")
if has_symbol == False:
    print("You would need a special symbol in your password (!@#$%&*)")




