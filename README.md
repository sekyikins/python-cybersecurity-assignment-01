# CyberGuard – Personal Security Monitoring System

## Project Overview

CyberGuard is a beginner-level Python cybersecurity project developed to demonstrate basic account security monitoring concepts.

The system collects account information from a user and performs simple security checks based on failed login attempts, account status, and password length.

## Features

- **Account Information Collection:** Collects the username, email address, age, and IP address.
- **Failed Login Monitoring:** Accepts the number of failed login attempts and classifies the activity.
- **Security Alerts:** Displays different alerts depending on the number of failed login attempts.
- **Account Status Verification:** Determines whether an account is active or inactive.
- **Password Strength Assessment:** Classifies passwords as weak, moderate, or strong based on their length.

## Security Assessment Rules

### Failed Login Attempts

| Failed Attempts | Security Assessment |
|---|---|
| 0 | No failed login attempts detected |
| 1–4 | Low security alert |
| 5 or more | Critical warning: Possible brute-force attack |

### Account Status

- Active: The account is reported as active.
- Inactive: The system reports that account access is disabled.

### Password Strength

| Password Length | Classification |
|---|---|
| Fewer than 8 characters | Weak |
| 8–11 characters | Moderate |
| 12 or more characters | Strong |

## Technologies Used

- Python
- Visual Studio Code

## How to Run the Project

1. Install Python on your computer.
2. Clone or download this repository.
3. Open the project folder in Visual Studio Code or a terminal.
4. Run the following command:

```bash
python cyberguard.py
```
