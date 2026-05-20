employees = [
"EMP001:John_Smith:Engineering:SENIOR",
"EMP002:Sarah_Johnson:HR:MANAGER",
"EMP003:Mike_Brown:Finance:JUNIOR",
"EMP004:Lisa_Davis:Engineering:MANAGER",
"EMP005:Tom_Wilson:Security:SENIOR"
]
department_access_rights = {
"Engineering": {"LAB", "SERVER_ROOM", "OFFICE", "PARKING"},
"HR": {"HR_OFFICE", "OFFICE", "PARKING", "MEETING_ROOM"},
"Finance": {"FINANCE_OFFICE", "OFFICE", "PARKING"},
"Security": {"ALL_AREAS"}
}
access_logs = [
"EMP001:LAB:SUCCESS:09:15",
"EMP002:HR_OFFICE:SUCCESS:09:30",
"EMP003:SERVER_ROOM:FAILED:10:00",
"EMP001:SERVER_ROOM:SUCCESS:10:15",
"EMP004:LAB:SUCCESS:11:00",
"EMP005:FINANCE_OFFICE:SUCCESS:11:30",
"EMP002:SERVER_ROOM:FAILED:12:00",
"EMP003:FINANCE_OFFICE:SUCCESS:14:00"
]
employee_db = {}
for emp in employees:

    emp_id, name, dept, level = emp.split(":")

    employee_db[emp_id] = {
        "Name": name.replace("_", " "),
        "Department": dept,
        "Level": level
    }
total_attempts = len(access_logs)
successful = 0
failed = 0
violations = []
dept_report = {}
area_report = {}
for log in access_logs:
    emp_id, area, status, hour, minute = log.split(":")
    time = hour + ":" + minute
    emp_info = employee_db[emp_id]
    name = emp_info["Name"]
    dept = emp_info["Department"]
    if status == "SUCCESS":
        successful += 1
        dept_report[dept] = dept_report.get(dept, 0) + 1
    else:
        failed += 1
    allowed_areas = department_access_rights[dept]
    if "ALL_AREAS" not in allowed_areas and area not in allowed_areas:
        violations.append(
            f"{emp_id} ({name} - {dept}): Attempted access to {area}"
        )
    if area not in area_report:
        area_report[area] = {
            "SUCCESS": 0,
            "FAILED": 0
        }
    area_report[area][status] += 1
print("Employee Access Control Report:\n")
print("Employee Database:\n")
for emp_id, details in employee_db.items():
    print(f"{emp_id}: {details['Name']} "
          f"({details['Department']} - {details['Level']})")
print("\nAccess Summary:\n")
print("Total Access Attempts:", total_attempts)
print("Successful Access:", successful)
print("Failed Access:", failed)
print("\nSecurity Violations Detected:\n")
for violation in violations:
    print(violation)
print("\nDepartment-wise Access Report:\n")
for dept, count in dept_report.items():
    print(f"{dept}: {count} successful access attempts")
print("\nMost Active Areas:\n")
for area, stats in area_report.items():
    total = stats["SUCCESS"] + stats["FAILED"]
    print(f"{area}: {total} attempts "
          f"({stats['SUCCESS']} successful, "
          f"{stats['FAILED']} failed)")