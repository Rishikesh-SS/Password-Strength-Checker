print("Hi, welcome to your password checker which you can use to create a strong password for sites you may use.")
print("")
print("This will ensure your password is strong for security purposes.")
print("")

def main():    
    score = calculate_strength_score()
    
    if score == 5:
        print("This is a strong score! You may keep this password.")
        
    elif score == 3 or score == 4:
        print("This is a solid score, but you can make some changes. Please read the feedback and recreate a strong password.")
        
    else: 
        print("This is a weak score. Read the feedback and recreate your password. ")
        
    feedback_1()
    feedback_2()
    feedback_3()
    feedback_4()
    feedback_5()
    
    if score != 5:
        print("")
        global password
        password = create_password()
        main()
    
    

def create_password():
    password = input("Enter your password here: ")
    password = password.strip()
    print("")
    return password
    
password = create_password()

def check_password_length():
    count = 0
    
    if len(password) >= 15:
        count += 1
        
    return count
    
def feedback_1():
    length = check_password_length()
    if length == 0:
        print("")
        print("Your password must be at least 15 characters long.")
    
    

def check_capital_letters():
   
    total = 0
    
    for ch in password:
        if ch.isupper():
            total += 1
    
    count = 0 
    
    if total >= 3:
        count += 1
    
    return count 
    
def feedback_2():
    caps = check_capital_letters()
    if caps == 0:
        print("")
        print("You must have at least 3 capital letters.")
    

def check_numbers():
    
    total = 0
   
    for ch in password:
        if ch.isdigit():
            total += 1
    
    count = 0 
    
    if total >= 3:
        count += 1
    
    return count

def feedback_3():
    numbers = check_numbers()
   
    if numbers == 0:
        print("")
        print("You need at least 3 numbers.")
    

def lower_case_check():
    
    total = 0 
    
    for ch in password:
        if ch.islower():
            total += 1
    
    count = 0 
    
    if total >= 3:
        count += 1
    
    return count
    
def feedback_4():
    non_caps = lower_case_check()
    
    if non_caps == 0:
        print("")
        print("You need at least 3 lower case letters.")
    

def check_special_characters():
    
    total = 0 
    
    for ch in password:
        if not ch.isalnum():
            total += 1
        
    count = 0 
    
    if total >= 3:
        count += 1
    
    return count 
    
def feedback_5():
    special = check_special_characters()
    
    if special == 0:
        print("")
        print("You need at least 3 special characters.")
        
def calculate_strength_score():
    
    total_score = check_password_length() + check_capital_letters() + check_numbers() + lower_case_check() + check_special_characters()
    
    return total_score
    
main()

