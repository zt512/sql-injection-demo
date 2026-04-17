from database import cursor

def secure_login(username, password):
    query = "SELECT * FROM users WHERE username = ? AND password = ?"
    
    cursor.execute(query, (username, password))
    result = cursor.fetchone()
    
    if result:
        return "Login SUCCESS (secure)"
    else:
        return "Login failed"