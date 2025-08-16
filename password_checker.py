import re

# Common weak passwords list
COMMON_PASSWORDS = {"password", "123456", "qwerty", "letmein", "iloveyou", "admin", "welcome"}

def has_mixed_characters(pwd):
    """Check if password has letters + (numbers or symbols)."""
    return bool(re.search(r'[A-Za-z]', pwd)) and bool(re.search(r'\d', pwd) or re.search(r'[^A-Za-z0-9]', pwd))

def is_repeated_char(pwd):
    """Reject if only one character is repeated."""
    return len(set(pwd)) == 1

def is_sequential(pwd):
    """Reject simple predictable sequences."""
    sequences = ["123456789", "987654321", "abcdefghijklmnopqrstuvwxyz", "qwertyuiop"]
    return any(pwd.lower() in seq for seq in sequences)

def is_visual_confusing(pwd):
    """Reject visually confusing patterns."""
    confusing = ["IlIl", "l1l1", "O0O0"]
    return any(c in pwd for c in confusing)

def validate_password(pwd):
    """Main password validation function."""
    if len(pwd) < 8 or len(pwd) > 20:
        return False, "Password length must be 8–20 characters."
    if pwd.lower() in COMMON_PASSWORDS:
        return False, "Password is too common."
    if is_repeated_char(pwd):
        return False, "Password is repeating same character."
    if is_sequential(pwd):
        return False, "Password is a predictable sequence."
    if is_visual_confusing(pwd):
        return False, "Password is visually confusing."
    if not has_mixed_characters(pwd):
        return False, "Password must include letters and numbers/symbols."
    return True, "Password is valid!"
