import os
import random
import pandas as pd

os.makedirs("data", exist_ok=True)

subjects = ["Mathematics", "Physics", "Computer Science", "Data Structures", "Electronics"]
sections = ["A", "B", "C"]
rows = []

for i in range(1, 86):
    student_id = f"STU{i:03d}"
    section = random.choice(sections)
    subject = random.choice(subjects)
    held = random.randint(20, 40)
    attended = random.randint(10, held)
    remaining = random.randint(5, 15)
    rows.append([student_id, section, subject, held, attended, remaining])

# Special edge-case rows for testing (exact 75% and 0 classes held)
rows.append(["STU086", "A", "Mathematics", 40, 30, 10])
rows.append(["STU087", "B", "Physics", 0, 0, 20])

df = pd.DataFrame(rows, columns=[
    "student_id", "section", "subject", "classes_held", "classes_attended", "remaining_classes"
])
df.to_csv("data/attendance.csv", index=False)
print("Success! Created data/attendance.csv with", len(df), "rows.")
