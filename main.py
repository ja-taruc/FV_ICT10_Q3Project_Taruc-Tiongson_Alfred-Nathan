from js import document, window

def submit_form(event=None):
    username = document.getElementById("username").value # To get the value of the "username" input field
    password = document.getElementById("password").value # To get the value of the "password" input field
    result = document.getElementById("result")

    message = ""
    is_success = False 

    #For the username and password requirements
    username_too_short = len(username) < 7
    password_too_short = len(password) < 10
    has_letter = any(ch.isalpha() for ch in password)
    has_number = any(ch.isdigit() for ch in password)

    
    if username_too_short and password_too_short:
        message = (
            "Incomplete registration: Username is too short and password is too short. "
            "Please fix your username and password." # If the both the username and password is below the required length
        )

    elif username_too_short:
        message = (
            "Incomplete registration: Username is too short. " 
            "Please fix your username." # If the username is below the required length
        )

    elif password_too_short and not has_letter and not has_number:
        message = (
            "Incomplete registration: Password is too short. "
            "It must contain at least 10 characters, one letter, and one number." #If the password doesn't meet the required length and doesn't contain a letter and a number
        )

    elif password_too_short and not has_letter:
        message = (
            "Incomplete registration: Password is too short and must contain at least one letter." # If the password is below the required length and does not have a letter
        )

    elif password_too_short and not has_number:
        message = (
            "Incomplete registration: Password is too short and must contain at least one number." # If the password is below the required length and does not have a number
        )

    elif password_too_short:
        message = (
            "Incomplete registration: Password is too short. "
            "It must contain at least 10 characters." # If the password is below the required length
        )

    elif not has_letter and not has_number:
        message = (
            "Incomplete registration: Password must contain at least one letter and one number." # If the password does not contain a number and letter
        )

    elif not has_letter:
        message = (
            "Incomplete registration: Password must contain at least one letter." #If the password does not contain a letter
        )

    elif not has_number:
        message = (
            "Incomplete registration: Password must contain at least one number." # If the password does not contain a number
        )

    else:
        message = f"Successfully created your account, {username}!"
        is_success = True
        window.location.href = "checker.html" # If else is followed, this will redirect the user to the Team Registration


    result.innerText = message
    result.style.display = "block"
    result.className = "message " + ("success" if is_success else "error")