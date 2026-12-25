print("To choose a password, you must follow the rules below:" , "1. The password must be longer than 8 characters.",

"2. The password must contain at least one English letter and at least one special character (e.g. !, @, $).",

"3. The password must not be the same as the username.",

"4. The password must not be entirely lowercase or entirely uppercase.",

"5. The password must not be the swapcase version of the username.",

"6. The password must not be the username with letters replaced by similar symbols (e.g. @ instead of a, ! or | instead of i, $ instead of s, 0 instead of o).",

"7. The password must not be a common password or a variation of the word \"password\".",

sep="\n")

special_char="!@#$%^&*()-_=+[]{};:',.<>?/\\|"

letters= {'@':'a','!':'i','|':'i', '$':'s','0':'o'}

common_pass = ('password', '111111' ,"12345" ,"12345678" ,"123456",
"123456789", "qwerty", "asdfgh", "zxcvbnm", "password", 'admin',
'P@s$w0rd')

username= input("Please enter username: " )

while True:
    
    
    password= input("Please enter password: ")

    score = 0
    errors = []
    special_found = False
    new_password=password.lower()
    new_user=username.lower()
    

    #rule 1
    if len(password)>= 8:
        score += 1
    else:
        errors.append("1. The password must be longer than 8 characters.")

    #rule 2

    for char in password:
        if char in special_char:

            special_found = True
        
            break
        
    if special_found:
        
        score += 1 
    else:
        errors.append("2. The password must contain at least one English letter and at least one special character (e.g. !, @, $).")

    #rule 3
    if password.lower() !=username.lower():
        score += 1
    else:
        errors.append("3. The password must not be the same as the username.")

    #rule 4
    if password != password.lower() and password != password.upper():
        score +=1
    else:
        errors.append("4. The password must not be entirely lowercase or entirely uppercase.")

    #rule 5
    if username.swapcase() != password :
        score += 1
    else:
        errors.append("5. The password must not be the swapcase version of the username.")

    #rule 6

    for k , v in letters.items():
            new_password=new_password.replace(k, v)
            

    if new_password != new_user:
        score +=1
    else:
        errors.append("6. The password must not be the username with letters replaced by similar symbols (e.g. @ instead of a, ! or | instead of i, $ instead of s, 0 instead of o).",)

    #rule 7

    if password not in common_pass:
        score += 1
    else:
        errors.append("7. The password must not be a common password or a variation of the word \"password\".",)

    print(f"Password strength {score}/7")


    if score ==7:
        print("Level: Strong password, all checks passed!")
        break
    else:
        print('Level: Weak password, please try another one.')
        print("Failed checks:" )
        for failed_checks in errors:
            print(failed_checks, sep="\n")

        