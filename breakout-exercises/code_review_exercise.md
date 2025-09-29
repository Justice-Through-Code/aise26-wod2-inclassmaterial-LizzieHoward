# Code Review Exercise - In-Class Breakout

**Duration:** 15 minutes  
**Format:** Individual work with team discussion  
**Objective:** Practice identifying security vulnerabilities and writing professional code review comments

---

## The Code to Review

You're reviewing this Python authentication code that has multiple security issues. Your job is to find them and provide professional feedback.

```python

import requests
import sqlite3
import hashlib

API_KEY = "sk-live-1234567890abcdef"  
DATABASE_URL = "postgresql://admin:password123@localhost/prod" #
DEBUG_MODE = True

def authenticate_user(username, password):
    conn = sqlite3.connect("users.db")
    query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
    result = conn.execute(query).fetchone()
    
    print(f"Login attempt: {username}:{password}") 
    response = requests.post("https://api.auth.com/verify", 
                           data={"user": username, "key": API_KEY})
    
    return response.json()

def reset_password(user_id, new_password):
    conn = sqlite3.connect("users.db")
    query = f"UPDATE users SET password='{new_password}' WHERE id={user_id}" 
    conn.execute(query)
    conn.commit()
    
def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()

def admin_check(user_id):
    if user_id == 1 or user_id == "admin":
        return True
    return False
```

---

## Your Task (10 minutes individual work)

**Find and document at least 6 security issues** using this professional format:


## Code Review Comments
**🟢 SUGGESTION: Proactive Improvement/Best Practice **

**Line 14:** 
This code would benefit from ingrating a security tool.

**Impact:** 
Implementing this suggestion can help identify security errors early, improve code quality, and reduce future technical debt.

**Suggestion:** 

```python
import auth_system.py
```

**Priority:** High




**🔴 SECURITY: Sensitive Information (API Key)**

**Line 19:** The API Key is hardcoded directly in the source code:
```python
API_KEY = "sk-live-1234567890abcdef"  
```
Hardcoding secrets in source files makes it easy for attackers to discover and misuse them, esspecially if the codebase is ever shared or published. This can result in account compromise, unauthorized API access, and financial loss. 

**Impact:** 
An attacker who obtains this API key could access protected resources, impersonate the user, perform unauthorized actions, or incur unexpected costs.

**Suggestion:** 
Store secrets such as API keys in enciroment variables or dedicated secret management services, never in code. Use a '.env' file with appropriate access controls and a lbrary like 'python-dotenv' to load secrets securely: 
```python
# Instead of this vulnerable code:
API_KEY = "sk-live-1234567890abcdef"  

# Use this secure approach:
import os

API_KEY = os.gotenv("API_KEY")
```
Be sure to add `.env` and other secret files to `.gitignore` to prevent them from being committed to version control.

**Priority:** Critical

**🔴 SECURITY: Sensitive Information Exposure (Hardcoded Database Credentials)**

**Line 20:**
```python
DATABASE_URL = "postgresql://admin:password123@localhost/prod"
```
Hardcoding database credentials directly in source code exposes sensitive information to anyone with access to the repository. If the code is ever shared, published, or compromised, attackers could gain direct access to the production database.

**Impact:**  
Attackers with access to these credentials could connect to the database, exfiltrate or modify data, escalate privileges, or disrupt service, resulting in major data breaches and system compromise.

**Suggestion:**  
Store database credentials in environment variables or a secure secrets manager, never in code. Use a `.env` file with appropriate access controls and load variables using a library such as `python-dotenv`:
```python
# Vulnerable code:
DATABASE_URL = "postgresql://admin:password123@localhost/prod"

# Secure code:
import os
DATABASE_URL = os.getenv("DATABASE_URL")
```
Ensure that `.env` and other secret files are added to `.gitignore` so they are never committed to version control.

**Priority:** Critical

**🔴 SECURITY: SQL Injection Vulnerabilty**
**Line 25:** The query uses Python f-string formatting to interpolate user-provided input directly into the SQL statement:
```python
query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
```
This approach is vulnerable to SQL injection attacks, allowing a malicious user to manipulate the query and access or modify unauthorized data.

**Impact:** Attacker could log in as any user, exfiltrate or modify sensitive data, or execute destructive SQL statements. This could result in data breaches, privilege escalation, or service disruption.

**Suggestion:** 
Use parmeterized queries to safely handle user input and prevent SWL injection:
```python
# Vulnerable code:
conn = sqlite3.connect("users.db")
query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
result = conn.execute(query)

# Secure code:
conn = sqlite3.connect("users.db")
query = "SELECT * FROM users WHERE username=? AND password=?"
result = conn.execute(query, (username, password)).fetchone()
```
Parameterized queries ensure user data is never executed as part of the SQL command, effectively mitigating SQL injection risks.

**Priority:** Critical


**🔴 SECURITY: Sensitive Information (Login Credentials)**
**Line 29:** Credentials ('username' and 'password') are printed directly to the terminal.
```python
print(f"Login attempt: {username}:{password}")
```
This practice exposes sensitive authentication data to anyone with access to application logs or the terminal, increasing the risk of credential theft and unauthorized access.

**Impact:** An attacker or unauthorized user with access to logs could easily obtain valid usernames and passwords, leading to account compromise, data breaches, and privilege escalation.

**Suggestion:** 
Do not log sensitive information such as passowrds, if logging is required for debugging or auditing, log only non-sensitve data and ensure those logs are securly stored.
```python
# Instead of this vulnerable code:
print(f"Login attempt: {username}:{password}")

# Use this secure approach:
print(f"Login attempt: {usernae})
```
For additional security, consider using a dedicated logging framework with appropriate log levels, and never log secrets or credentials.

**Priority:** Critical


For additional security, consider using a dedicated logging framework with appropriate log levels, and never log secrets or credentials.



**🔴 SECURITY: **
**Line 36:** Function allows anyone to change password of a user by knowing only the username.
```python
def reset_password(user_id, new_password):
    conn = sqlite3.connect("users.db")
    query = f"UPDATE users SET password='{new_password}' WHERE id={user_id}" 
    conn.execute(query)
    conn.commit()
```
This function allows password changes for any user, without verifying the user's identity or old password. An attacker with knowledge of a user's ID could reset their password and gain unauthorized access.

**Impact:** Attackers could take over user accounts, exfiltrate or modify sensitive data, or cause service disruption. This could lead to data breaches and privilege escalation.

**Suggestion:** 

```python
# Vulnerable code:
def reset_password(user_id, new_password):
    conn = sqlite3.connect("users.db")
    query = f"UPDATE users SET password='{new_password}' WHERE id={user_id}"
    conn.execute(query)
    conn.commit()

# Secure code:
# Secure code:
def reset_password(user_id, old_password, new_password):
    conn = sqlite3.connect("users.db")
    # Verify old password
    verify_query = "SELECT password FROM users WHERE id=?"
    result = conn.execute(verify_query, (user_id,)).fetchone()
    if result and result[0] == old_password:
        update_query = "UPDATE users SET password=? WHERE id=?"
        conn.execute(update_query, (new_password, user_id))
        conn.commit()
        print("Password updated successfully.")
    else:
        print("Invalid credentials. Password not changed.")

```
Alternatively, require a secure reset token sent to the user's verified email, or restrict password resets to admin users with the proper permissions.

**Priority:** Critical

# Collaboration Note

> The primary code review and security analysis for this project was conducted by Lizzie Howard, with collaborative feedback and vulnerability best practices provided by GitHub Copilot (model GPT-4).
    
---

## Hints

- Look for hardcoded secrets and credentials
- Check for SQL injection risks in string-formatted queries
- Watch for logging of sensitive data
- Ensure passwords are hashed with modern algorithms
- Validate inputs and handle errors
- Avoid insecure external API usage without checking responses
- Beware of hidden backdoors and insecure defaults

---

## Team Discussion (5 minutes)

**Share with your breakout room:**
1. Which issues did you find?
2. Which ones did you miss?
3. How would you prioritize fixing them?
4. What was challenging about writing professional review comments?

**Discussion Questions:**
- What makes a code review comment helpful vs. just critical?
- How do you balance being thorough with being constructive?
- What would you want to see in a review of your own code?

---

---

## Real-World Application

These are the exact types of issues you'll encounter in professional code reviews:
- **Hardcoded secrets** appear in ~15% of repositories
- **SQL injection** remains a top security vulnerability
- **Weak password hashing** affects millions of users
- **Missing input validation** leads to data breaches

The review skills you practice here directly apply to protecting your team's production systems.