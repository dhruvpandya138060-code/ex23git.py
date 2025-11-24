import re
def validate_pan(pan):
    """
    Validate Indian PAN card number.
    Format: 5 letters + 4 digits + 1 letter (e.g., ABCDE1234F)
    """
    pattern = r'^[A-Z]{5}[0-9]{4}[A-Z]$'
    if re.match(pattern, pan):
        return True
    else:
        return False
def validate_email(email):
  
    Validate Email ID.
    Basic format: something@domain.com
  
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if re.match(pattern, email):
        return True
    else:
        return False
if __name__ == "__main__":
    pan_input = input("Enter PAN card number: ").upper()  # Convert to uppercase
    email_input = input("Enter Email ID: ")
    # Validate PAN
    if validate_pan(pan_input):
        print(" PAN card number is valid.")
    else:
        print(" PAN card number is invalid.")
    # Validate Email
    if validate_email(email_input):
        print("Email ID is valid.")
    else:
        print(" Email ID is invalid.")
