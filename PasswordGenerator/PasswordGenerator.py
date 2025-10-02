import random  
import string  

def generate_password(length=12):
    """
    Generate a random secure password.
    
    Parameters:
    length (int): The length of the password (default is 12)
    
    Returns:
    str: Generated password or None if length < 6
    """
    # Check if the requested password length is too short
    if length < 6:
        print("Password length should be at least 6 characters.")
        return None

    # Combine all possible characters: letters (uppercase + lowercase), digits, and punctuation
    characters = string.ascii_letters + string.digits + string.punctuation
    
    # Randomly select 'length' number of characters from the combined list
    password = ''.join(random.choice(characters) for _ in range(length))
    
    # Return the generated password
    return password

# This part runs when the script is executed directly
if __name__ == "__main__":
    # Ask the user to input the desired password length
    length = int(input("Enter password length: "))
    
    # Generate the password using the function
    password = generate_password(length)
    
    # If a password was successfully generated, print it
    if password:
        print("Generated password:", password)
