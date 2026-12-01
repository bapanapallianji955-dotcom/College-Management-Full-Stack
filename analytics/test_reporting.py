import unittest

from reporting import summarize


class ReportingTests(unittest.TestCase):
    def test_calculates_weighted_attendance_and_fee_rates(self):
        result = summarize(
            {
                "students": [
                    {"department": "Computer Science", "semester": "4th"},
                    {"department": "Computer Science", "semester": "4th"},
                    {"department": "Civil", "semester": "2nd"},
                ],
                "courses": [{"id": "course-1"}],
                "fees": [{"total": 1000, "paid": 750}],
                "attendance": [
                    {"total": 10, "present": 9},
                    {"total": 30, "present": 18},
                ],
            }
        )

        self.assertEqual(result["attendanceRate"], 67.5)
        self.assertEqual(result["feeCollectionRate"], 75.0)
        self.assertEqual(result["feeDue"], 250)
        self.assertEqual(result["studentCount"], 3)
        self.assertEqual(
            result["departmentBreakdown"],
            [
                {"department": "Civil", "students": 1},
                {"department": "Computer Science", "students": 2},
            ],
        )

    def test_empty_data_has_zero_rates(self):
        result = summarize({})

        self.assertEqual(result["attendanceRate"], 0)
        self.assertEqual(result["feeCollectionRate"], 0)
        self.assertEqual(result["departmentBreakdown"], [])


if __name__ == "__main__":
    unittest.main()
