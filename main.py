from vulnerable import vulnerable_login
from secure import secure_login

print("=== SQL Injection Demo ===")

username = input("Username: ")
password = input("Password: ")

print("\n[VULNERABLE VERSION]")
print(vulnerable_login(username, password))

print("\n[SECURE VERSION]")
print(secure_login(username, password))