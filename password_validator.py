def check_password_strength(password: str) -> dict:
    """Validates password strength."""
    if len(password) < 8:
        return {
            "is_valid": False,
            "score": 0,
            "error": "Password must be at least 8 characters long."
        }
    
    # Efficiently check character types
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_symbol = any(not c.isalnum() for c in password)

    score = sum([has_upper, has_lower, has_digit, has_symbol])
    
    # Requirement: Must have at least one uppercase and one digit
    if not (has_upper and has_digit):
        return {
            "is_valid": False,
            "score": score,
            "error": "Password must contain at least one uppercase letter and one number."
        }
        
    return {
        "is_valid": True,
        "score": score,
        "error": None
    }

if __name__ == "__main__":
    print("Welcome! Let's check how strong your password is.")
    
    while True:
        user_input = input("\nEnter a password (or type 'exit' to quit): ").strip()
        
        if user_input.lower() == 'exit':
            print("Goodbye!")
            break
            
        result = check_password_strength(user_input)
        
        print("\n--- Evaluation ---")
        if not result['is_valid']:
            print(f"❌ {result['error']}")
            print(f"Current Strength Rating: {result['score']}/4")
        else:
            print("✅ Awesome, that looks like a solid password!")
            print(f"Current Strength Rating: {result['score']}/4")
            if result['score'] < 4:
                print("Tip: Adding a symbol (like !, @, #) would increase your security score.")
            else:
                print("Excellent! You've used a diverse mix of characters.")
            break
