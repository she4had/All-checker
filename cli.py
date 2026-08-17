#!/usr/bin/env python3
"""
Spotify Email Checker - Simple & Clean Version
Dev: https://github.com/cobical
"""

import requests
import sys
import time

def check_spotify_email(email):
    """Check if email is registered on Spotify"""
    if not email or '@' not in email:
        return None, "Invalid email format"
    # --------------------------------------------- Api
    UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
    url = f"https://spclient.wg.spotify.com/signup/public/v1/account?validate=1&email={email}"
    headers = {
        "Accept": "*/*",
        "Pragma": "no-cache",
        "User-Agent": UA
    }
    
    try:
        response = requests.get(url, headers=headers, timeout=15)
        text = response.text
        
        registered_indicators = [
            "Ese correo electrónico ya está registrado en una cuenta.",
            "That email is already registered to an account",
            "Cette adresse e-mail est déjà associée à un compte.",
            "already registered"
        ]
        
        if any(indicator in text for indicator in registered_indicators):
            return True, "EMAIL REGISTERED"
        else:
            return False, "EMAIL NOT REGISTERED"
            
    except requests.exceptions.Timeout:
        return None, "ERROR: Request timeout"
    except requests.exceptions.ConnectionError:
        return None, "ERROR: Connection error"
    except Exception as e:
        return None, f"ERROR: {str(e)}"

def loading_animation(message="Checking", duration=2):
    """Simple loading animation"""
    for i in range(duration * 5):
        dots = "." * ((i % 3) + 1)
        sys.stdout.write(f'\r{message}{dots}   ')
        sys.stdout.flush()
        time.sleep(0.2)
    print()

def main():
    print("\n" + "-" * 50)
    print(" Spotify Email Checker")
    print(" Dev       : https://github.com/cobical")
    print(" Description : This tool is for educational purposes only.")
    print("               It checks whether a Spotify account email is valid or not.")
    print("-" * 50 + "\n")
    
    # --------------------------------------------- Get email from argument or input
    if len(sys.argv) > 1:
        email = sys.argv[1]
    else:
        email = input("Enter email to check: ").strip()
    
    if not email:
        print("Error: Email cannot be empty!")
        return
    
    print(f"\nChecking: {email}")
    loading_animation("Checking", 2)
    
    # --------------------------------------------- Check email
    is_registered, message = check_spotify_email(email)
    
    # --------------------------------------------- Display result
    print("\n" + "-" * 40)
    if is_registered is True:
        print(f"✗ RESULT: EMAIL IS REGISTERED")
        print(f"✗ The email '{email}' is already registered on Spotify")
    elif is_registered is False:
        print(f"✓ RESULT: EMAIL IS NOT REGISTERED")
        print(f"✓ The email '{email}' is available for registration")
    else:
        print(f"✗ ERROR OCCURRED")
        print(f"✗ {message}")
    print("-" * 40)

if __name__ == "__main__":
    main()
    print("\nDev: https://github.com/cobical")
