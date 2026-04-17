SQL Injection Demo (Python)

A cybersecurity-focused project demonstrating how SQL Injection attacks work and how to prevent them using secure coding practices.

Features:
    Vulnerable login system susceptible to SQL Injection.
    Secure login system using parameterised queries.
    SQLite database for user authentication.
    Side-by-side comparison of insecure vs secure implementations.

Showcase of SQL Injection:

This project demonstrates a classic SQL Injection attack:

**Input:**

```
Username: admin
Password: ' OR '1'='1
```

Result:
    Vulnerable version → Login bypassed.
    Secure version → Attack prevented.

Security Concepts Shown:
    SQL Injection.
    Input sanitisation.
    Parameterised SQL queries.
    Secure authentication practices.

Installation

```bash
pip install -r requirements.txt
```

Usage

```bash
python main.py
```

Example:
    Run the program.
    Test normal login (`admin / password123`).
    Attempt SQL Injection attack.
    Observe difference between vulnerable and secure systems.

Future Improvements:
    Hash passwords instead of storing plain text.
    Expand to web-based application (Flask).
    Add logging of suspicious activity.

Author:
Zain Talib
