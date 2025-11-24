import string
import random
import re
import secrets
from getpass import getpass

# --- Password Generator Function ---

def generate_secure_password(length=12):
    """Generates a cryptographically secure, complex password."""
    
    # Define the character sets
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    special = string.punctuation

    # Combine all characters for the main pool
    all_chars = lowercase + uppercase + digits + special

    # Ensure the password meets complexity requirements by guaranteeing
    # at least one character from each required type.
    password = []
    
    # 1. Guarantee at least one of each type
    password.append(secrets.choice(lowercase))
    password.append(secrets.choice(uppercase))
    password.append(secrets.choice(digits))
    password.append(secrets.choice(special))
    
    # 2. Fill the remaining length with random choices from the full pool
    if length > 4:
        remaining_length = length - 4
        password.extend(secrets.choice(all_chars) for _ in range(remaining_length))

    # 3. Shuffle the list to ensure the required characters are not always at the start
    random.shuffle(password)

    return "".join(password[:length]) # Return the final password, truncated to requested length

# --- Password Strength Checker Function ---

def check_password_strength(password):
    """
    Evaluates password strength based on length and character diversity.
    Uses a simple rule-based scoring system.
    """
    
    # 1. Initialize Score and Feedback List
    score = 0
    feedback = []
    
    # Define criteria flags using regular expressions (re)
    # Note: re is a standard library, suitable for non-AI projects.
    has_lowercase = bool(re.search(r'[a-z]', password))
    has_uppercase = bool(re.search(r'[A-Z]', password))
    has_digit = bool(re.search(r'\d', password))
    has_special = bool(re.search(r'[`~!@#$%^&*()\-_+=|\\:;"\'<,>.?/]', password))
    
    # 2. Scoring based on character diversity (up to 4 points)
    if has_lowercase: score += 1
    if has_uppercase: score += 1
    if has_digit: score += 1
    if has_special: score += 1
        
    # 3. Scoring based on length (Max 3 points)
    length = len(password)
    if length < 8:
        feedback.append(" Too Short: Must be at least 8 characters.")
        # Penalize for being too short, setting score to 0
        score = 0 
    elif 8 <= length < 12:
        score += 1
    elif 12 <= length < 16:
        score += 2
    else: # Length >= 16
        score += 3
        
    # 4. Final Rating based on Total Score (Max score is 7)
    rating = "Weak"
    
    if score >= 6:
        rating = "Strong "
    elif score >= 4:
        rating = "Moderate "
    elif score > 0 and score < 4:
        rating = "Weak "
    elif score == 0:
        rating = "Very Weak "
        
    # 5. Provide specific feedback if weak
    if rating != "Strong ":
        if not has_lowercase: feedback.append("- Missing: lowercase letters.")
        if not has_uppercase: feedback.append("- Missing: uppercase letters.")
        if not has_digit: feedback.append("- Missing: numbers.")
        if not has_special: feedback.append("- Missing: special characters.")

    return rating, score, feedback

# --- Main Application Interface ---

def main_menu():
    """Main interface to run the password tool."""
    while True:
        print("\n=====  Offline Password Tool =====")
        print("1. Generate New Password")
        print("2. Check Password Strength")
        print("3. Exit")
        choice = input("Enter your choice (1-3): ")

        if choice == '1':
            try:
                length = int(input("Enter desired password length (min 8): ") or 12)
                if length < 8:
                    print("Length must be at least 8. Using 8.")
                    length = 8
                
                password = generate_secure_password(length)
                print("\nGenerated Password: ")
                print(f" {password}")
                print(f"Strength Check: {check_password_strength(password)[0]}")
            except ValueError:
                print("Invalid input. Please enter a number.")
                
        elif choice == '2':
            # Use getpass for secure input that doesn't show characters on screen
            password = getpass("Enter password to check: ")
            
            if not password:
                print("Password cannot be empty.")
                continue
                
            rating, score, feedback = check_password_strength(password)
            
            print("\n--- Strength Analysis ---")
            print(f"Rating: {rating}")
            print(f"Score: {score}/7")
            
            if feedback:
                print("\nSuggestions to Improve:")
                for item in feedback:
                    print(f"  {item}")
            else:
                print("Looks great! No specific suggestions needed.")
                
        elif choice == '3':
            print("Exiting Password Tool. Stay secure!")
            break
            
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main_menu()