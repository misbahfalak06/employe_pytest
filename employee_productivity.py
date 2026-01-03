import sys

def process_employee_data(argv=None):
    if argv is None:
        argv = sys.argv

    # Check command-line arguments
    if len(argv) == 8:
        script_name = argv[0]
        emp_id = argv[1]
        team_name = argv[2]
        month = argv[3]
        t1 = argv[4]   # Tasks in Category 1
        t2 = argv[5]   # Tasks in Category 2
        t3 = argv[6]   # Tasks in Category 3
        t4 = argv[7]   # Tasks in Category 4
    else:
        script_name = argv[0]
        emp_id = "EMP101"
        team_name = "Development"
        month = "January"
        t1 = "22"
        t2 = "25"
        t3 = "20"
        t4 = "23"

    # Convert task counts to integers
    tasks = [int(t1), int(t2), int(t3), int(t4)]

    # Calculate total and average
    total_tasks = sum(tasks)
    average_tasks = total_tasks / len(tasks)

    # Productivity analysis
    if average_tasks >= 25:
        productivity = "Excellent"
    elif average_tasks >= 20:
        productivity = "Good"
    elif average_tasks >= 15:
        productivity = "Average"
    else:
        productivity = "Needs Improvement"

    return {
        "script_name": script_name,
        "employee_id": emp_id,
        "team": team_name,
        "month": month,
        "tasks": tasks,
        "total": total_tasks,
        "average": average_tasks,
        "productivity": productivity
    }

if __name__ == "__main__":
    result = process_employee_data()

    print("Script Name:", result["script_name"])
    print("Employee ID:", result["employee_id"])
    print("Team Name:", result["team"])
    print("Month:", result["month"])
    print("Tasks Completed (Categories):", *result["tasks"])
    print("Total Tasks Completed:", result["total"])
    print("Average Tasks per Category:", result["average"])
    print("Productivity Level:", result["productivity"])
