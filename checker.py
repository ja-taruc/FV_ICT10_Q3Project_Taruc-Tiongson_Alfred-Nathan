from js import document

def submit_form(event=None): 
    registered = document.getElementById("registered").checked # To get the value of the "registered" checkbox
    medical = document.getElementById("medical").checked # To get the value of the "medical" checkbox
    section = document.getElementById("section").value # To get the value of the "section" dropdown
    grade = document.getElementById("grade").value # To get the value of the "grade" dropdown
    result = document.getElementById("result") # To get the element where we will display the result message

    message = ""
    is_success = False # Used to make HTML display the message in red for error

    if registered and not medical:
        message = "Incomplete registration: You haven't submitted a medical certificate, please submit it first." # If the user registered but didn't submit a medical certificate
    elif medical and not registered:
        message = "Incomplete registration: You haven't registered, please register first." # If the user submitted a medical certificate but didn't register
    elif not registered and not medical:
        message = "Please complete registration." # If the user didn't register and didn't submit a medical certificate
    elif not section:
        message = "Please select a section." # If the user didn't select a section
    elif not grade:
        message = "Please select a grade." # If the user didn't select a grade
    else:
        message = f"Successfully registered to {grade} {section}." # Format of the message pop up
        is_success = True # If the user completed registration and selected a section and grade

    result.innerText = message
    result.style.display = "block"
    result.className = "message " + ("success" if is_success else "error")