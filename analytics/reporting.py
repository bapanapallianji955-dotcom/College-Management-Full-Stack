def summarize(payload):
    students = payload.get("students", [])
    fees = payload.get("fees", [])
    attendance = payload.get("attendance", [])

    departments = {}
    semesters = {}
    for student in students:
        department = student.get("department") or "Not specified"
        semester = student.get("semester") or "Not specified"
        departments[department] = departments.get(department, 0) + 1
        semesters[semester] = semesters.get(semester, 0) + 1

    fee_total = sum(record["total"] for record in fees)
    fee_paid = sum(record["paid"] for record in fees)
    class_total = sum(record["total"] for record in attendance)
    classes_present = sum(record["present"] for record in attendance)

    return {
        "studentCount": len(students),
        "courseCount": len(payload.get("courses", [])),
        "feeTotal": round(fee_total, 2),
        "feePaid": round(fee_paid, 2),
        "feeDue": round(fee_total - fee_paid, 2),
        "feeCollectionRate": round(fee_paid / fee_total * 100, 1) if fee_total else 0,
        "attendanceRate": round(classes_present / class_total * 100, 1) if class_total else 0,
        "departmentBreakdown": [
            {"department": name, "students": count}
            for name, count in sorted(departments.items())
        ],
        "semesterBreakdown": [
            {"semester": name, "students": count}
            for name, count in sorted(semesters.items())
        ],
    }
