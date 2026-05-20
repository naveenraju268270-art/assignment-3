security_logs = [
"2024-01-15 09:15:23 | LOGIN_SUCCESS | user1@company.com | 192.168.1.10 | OFFICE",
"2024-01-15 09:16:45 | LOGIN_FAILED | admin@company.com | 203.45.67.89 | EXTERNAL",
"2024-01-15 09:17:12 | LOGIN_FAILED | admin@company.com | 203.45.67.89 | EXTERNAL",
"2024-01-15 09:17:45 | LOGIN_FAILED | admin@company.com | 203.45.67.89 | EXTERNAL",
"2024-01-15 09:18:01 | LOGIN_FAILED | root@company.com | 203.45.67.89 | EXTERNAL",
"2024-01-15 14:30:22 | LOGIN_SUCCESS | user2@company.com | 192.168.1.25 | OFFICE",
"2024-01-15 23:45:15 | LOGIN_SUCCESS | admin@company.com | 10.0.0.100 | VPN",
"2024-01-15 23:46:33 | DATA_ACCESS | admin@company.com | 10.0.0.100 | DATABASE",
"2024-01-15 02:15:44 | LOGIN_FAILED | guest@company.com | 156.78.90.123 | EXTERNAL",
"2024-01-15 02:16:12 | LOGIN_FAILED | guest@company.com | 156.78.90.123 | EXTERNAL"
]
suspicious_ips = {"203.45.67.89", "156.78.90.123"}
office_hours = {"09", "10", "11", "12", "13", "14", "15", "16", "17"}
critical_accounts = {"admin@company.com", "root@company.com"}
total_logs = len(security_logs)
login_attempts = 0
successful_logins = 0
failed_logins = 0
data_access_events = 0
ip_activity = {}
critical_activity = {}
after_hours = []
brute_force = {}
for log in security_logs:
    parts = log.split(" | ")
    timestamp = parts[0]
    event = parts[1]
    account = parts[2]
    ip = parts[3]
    location = parts[4]
    time = timestamp.split()[1]
    hour = time.split(":")[0]
    if "LOGIN" in event:
        login_attempts += 1
    if event == "LOGIN_SUCCESS":
        successful_logins += 1
    elif event == "LOGIN_FAILED":
        failed_logins += 1
    elif event == "DATA_ACCESS":
        data_access_events += 1
    if ip not in ip_activity:
        ip_activity[ip] = {
            "success": 0,
            "failed": 0,
            "data_access": 0,
            "locations": set()
        }
    ip_activity[ip]["locations"].add(location)
    if event == "LOGIN_SUCCESS":
        ip_activity[ip]["success"] += 1
    elif event == "LOGIN_FAILED":
        ip_activity[ip]["failed"] += 1
    elif event == "DATA_ACCESS":
        ip_activity[ip]["data_access"] += 1
    if event == "LOGIN_FAILED":
        if ip not in brute_force:
            brute_force[ip] = []
        brute_force[ip].append((account, time))
    if hour not in office_hours:
        after_hours.append(
            f"- {account} {event.lower().replace('_', ' ')} at {time} via {location}"
        )
    if account in critical_accounts:

        if account not in critical_activity:
            critical_activity[account] = []

        critical_activity[account].append(log)
print("Network Security Analysis Report:")
print("================================\n")
print("Security Events Summary:\n")
print("Total Log Entries:", total_logs)
print("Login Attempts:", login_attempts)
print("Successful Logins:", successful_logins)
print("Failed Logins:", failed_logins)
print("Data Access Events:", data_access_events)
print("\nBrute Force Attack Detection:\n")
for ip, attempts in brute_force.items():
    if len(attempts) >= 3:
        print("ALERT: Potential brute force attack detected!\n")
        print("IP Address:", ip)
        account_count = {}
        for acc, t in attempts:
            account_count[acc] = account_count.get(acc, 0) + 1
        print("Target Accounts:")
        for acc, count in account_count.items():
            print(f"- {acc} ({count} attempts)")
        print("Time Window:",
              attempts[0][1], "-", attempts[-1][1])
        print("Risk Level: HIGH\n")
print("IP Address Analysis:\n")
print("Suspicious IPs Activity:")
for ip in suspicious_ips:
    if ip in ip_activity:
        failed = ip_activity[ip]["failed"]
        locations = ", ".join(ip_activity[ip]["locations"])
        print(f"{ip}: {failed} failed attempts ({locations} access)")
print("\nInternal Network Activity:")
for ip, details in ip_activity.items():
    if ip not in suspicious_ips:
        print(f"{ip}: "
              f"{details['success']} successful login, "
              f"{details['data_access']} data access "
              f"({', '.join(details['locations'])})")
print("\nAfter-Hours Access Alerts:\n")
print("WARNING: Off-hours access detected\n")
for alert in after_hours:
    print(alert)
print("\nCritical Account Activity:\n")
for account, logs in critical_activity.items():
    print(f"{account}:\n")
    for item in logs:
        print("-", item)
    print()
print("Security Recommendations:\n")
print("1. IMMEDIATE: Block IP 203.45.67.89 - Multiple brute force attempts")
print("2. REVIEW: Investigate admin@company.com after-hours database access")
print("3. MONITOR: Watch for continued activity from 156.78.90.123")
print("4. POLICY: Consider implementing account lockout after 3 failed attempts")