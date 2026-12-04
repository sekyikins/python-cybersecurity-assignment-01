print("========================================")
print(" PERSONAL SECURITY MONITORING SYSTEM")
print("========================================")

print("Welcome, Security Analyst!")

username = input("Enter username: ")
email = input("Enter email address: ")
password = input("Enter password: ")
age = int(input("Enter age: "))
ip_address = input("Enter IP address: ")

failed_attempts = int(input("Enter the number of failed login attempts: "))

status = input("Is the account Active? (yes/no): ")
if status == "yes":
    account_active = True
else:
    account_active = False

print("\n--- INFORMATION SUMMARY ---")

print("Username:", username)
print("Email:", email)
print("Age:", age)
print("IP Address:", ip_address)

print("Failed Login Attempts:", failed_attempts)
if failed_attempts == 0:
    print("No failed login attempts detected")
elif failed_attempts < 5:
    print("Low security alert")
else:
    print("Critical warning: Possible brute-force attack")

print("Account Active:", account_active)
if account_active == False:
    print("Account access is currently disabled")
else:
    print("Account is active")

if len(password) < 8:
    print("Weak password")
elif len(password) <= 11:
    print("Moderate password")
else:
    print("Strong password")

print("\n--- OVERALL SECURITY ASSESSMENT ---")

if account_active == False:
    threat_level = "HIGH"
    recommendation = "Account is inactive. Contact the account administrator."

elif failed_attempts >= 5:
    threat_level = "CRITICAL"
    recommendation = "Investigate possible brute-force activity and secure the account."

elif failed_attempts >= 1:
    threat_level = "LOW"
    recommendation = "Monitor login activity and use a strong password."

else:
    threat_level = "NORMAL"
    recommendation = "No immediate security concerns detected."

print("Overall Threat Level:", threat_level)
print("Recommendation:", recommendation)
