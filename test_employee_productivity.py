from employee_productivity import process_employee_data


def test_default_values():
    result = process_employee_data(["employee_productivity.py"])

    assert result["employee_id"] == "EMP101"
    assert result["team"] == "Development"
    assert result["month"] == "January"
    assert result["total"] == 90
    assert result["average"] == 22.5
    assert result["productivity"] == "Good"


def test_command_line_arguments():
    args = [
        "employee_productivity.py",
        "EMP205",
        "QA",
        "February",
        "24",
        "26",
        "22",
        "25"
    ]

    result = process_employee_data(args)

    assert result["employee_id"] == "EMP205"
    assert result["team"] == "QA"
    assert result["total"] == 97
    assert result["average"] == 24.25
    assert result["productivity"] == "Good"
