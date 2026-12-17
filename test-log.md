# Test Log - Attendance Shortfall Alert System

## 1. Functional & Edge-Case Test Cases (10 Cases)

| Test ID | Scenario | Input (`held`, `attended`, `remaining`) | Expected Output | Actual Output | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| TC-01 | Safe attendance (> 75%) | `40, 32, 10` | `80.0%`, Needed: `0`, `Safe` | `80.0%`, Needed: `0`, `Safe` | Pass |
| TC-02 | Exact 75% boundary edge case | `40, 30, 10` | `75.0%`, Needed: `0`, `Safe` | `75.0%`, Needed: `0`, `Safe` | Pass |
| TC-03 | Recoverable shortfall | `40, 28, 10` | `70.0%`, Needed: `8`, `Recoverable` | `70.0%`, Needed: `8`, `Recoverable` | Pass |
| TC-04 | Exact boundary of recoverable | `40, 27, 12` | `67.5%`, Needed: `12`, `Recoverable` | `67.5%`, Needed: `12`, `Recoverable` | Pass |
| TC-05 | Not recoverable shortfall | `40, 20, 10` | `50.0%`, Needed: `40`, `Not recoverable` | `50.0%`, Needed: `40`, `Not recoverable` | Pass |
| TC-06 | Zero classes held edge case | `0, 0, 20` | `0.0%`, Needed: `0`, `Recoverable` | `0.0%`, Needed: `0`, `Recoverable` | Pass |
| TC-07 | Zero remaining classes (< 75%) | `30, 20, 0` | `66.67%`, Needed: `10`, `Not recoverable` | `66.67%`, Needed: `10`, `Not recoverable` | Pass |
| TC-08 | CSV Export of At-Risk students | Upload `data/attendance.csv` | Downloads `at_risk_students.csv` | Downloaded cleanly | Pass |
| TC-09 | AI Student & Parent Alert Drafts | Select at-risk student ID | Polite alert quoting exact Pandas numbers | Quoted exact numbers accurately | Pass |
| TC-10 | AI HOD Section Executive Summary | Select Section `A` | Concise summary quoting exact counts | Generated accurate summary | Pass |

## 2. Prompt Iteration & Improvement Note
* **Initial Prompt:** Asked the model to "write an attendance warning message for the student." The tone sounded slightly harsh, and the model occasionally rounded numbers on its own.
* **Improved Prompt:** Added explicit instructions: *"Use a supportive, polite, non-threatening tone. Always quote the exact numbers provided."*
* **Result:** Improved output quality—messages became encouraging and strictly preserved the exact attendance percentages and classes-needed figures computed by Pandas.
