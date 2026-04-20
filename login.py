import sqlite3

def login_user():
    username = input("Enter username: ")
    password = input("Enter password: ")
    
    # VULNERABILITY 1: Hardcoded database credentials
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    
    # VULNERABILITY 2: SQL Injection risk - unsafe query construction
    query = "SELECT * FROM users WHERE username = '" + username + "' AND password = '" + password + "'"
    
    print(f"Executing query: {query}")  # For debugging
    
    cursor.execute(query)
    user = cursor.fetchone()
    
    if user:
        print("Login successful!")
        return True
    else:
        print("Invalid credentials!")
        return False
    
    conn.close()  # VULNERABILITY 3: Connection never closed if exception occurs

# VULNERABILITY 4: No input validation/sanitization
def main():
    print("Welcome to Login System")
    login_user()

if __name__ == "__main__":
    main()
