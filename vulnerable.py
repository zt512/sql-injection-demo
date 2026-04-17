from database import cursor

def vulnerable_login(username, password):
    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
    
    cursor.execute(query)
    result = cursor.fetchone()
    
    if result:
        return "Login SUCCESS (vulnerable)"
    else:
        return "Login failed"