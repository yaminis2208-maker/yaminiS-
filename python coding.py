def check_password_strength(password):
    strength = 0
    
    # Check length
    if len(password) >= 8:
        strength += 1
    
    # Check if it has lowercase
    if any(c.islower() for c in password):
        strength += 1
    
    # Check if it has uppercase
    if any(c.isupper() for c in password):
        strength += 1
    
    # Check if it has digit
    if any(c.isdigit() for c in password):
        strength += 1
    
    # Check if it has special symbol
    if any(c in "!@#$%^&*()-_=+[]{};:,.<>?/\\|" for c in password):
        strength += 1
    
    # Give result
    if strength <= 2:
        return "Weak password"
    elif strength == 3 or strength == 4:
        return "Medium password"
    else:
        return "Strong password"

# Example
print(check_password_strength("abc"))         # Weak
print(check_password_strength("Abc123"))      # Medium
print(check_password_strength("Abc123@2025")) # Strong
