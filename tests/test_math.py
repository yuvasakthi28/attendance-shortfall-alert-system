import sys
import os
import pandas as pd

# Allow importing calculate_shortfall from the main folder
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from app import calculate_shortfall

def run_tests():
    # Test 1: Safe student (>= 75%)
    res1 = calculate_shortfall(pd.Series({"classes_held": 40, "classes_attended": 32, "remaining_classes": 10}))
    assert res1[0] == 80.0 and res1[1] == 0 and res1[2] == "Safe", f"Test 1 failed: {res1}"

    # Test 2: Exact 75% boundary edge case
    res2 = calculate_shortfall(pd.Series({"classes_held": 40, "classes_attended": 30, "remaining_classes": 10}))
    assert res2[0] == 75.0 and res2[1] == 0 and res2[2] == "Safe", f"Test 2 failed: {res2}"

    # Test 3: Recoverable at-risk student (held=40, attended=28 -> needs 8 classes, remaining=10)
    res3 = calculate_shortfall(pd.Series({"classes_held": 40, "classes_attended": 28, "remaining_classes": 10}))
    assert res3[0] == 70.0 and res3[1] == 8 and res3[2] == "Recoverable", f"Test 3 failed: {res3}"

    # Test 4: Not recoverable student (held=40, attended=20 -> needs 40 classes, remaining=10)
    res4 = calculate_shortfall(pd.Series({"classes_held": 40, "classes_attended": 20, "remaining_classes": 10}))
    assert res4[0] == 50.0 and res4[1] == 40 and res4[2] == "Not recoverable", f"Test 4 failed: {res4}"

    # Test 5: Zero classes held edge case (no division by zero error)
    res5 = calculate_shortfall(pd.Series({"classes_held": 0, "classes_attended": 0, "remaining_classes": 20}))
    assert res5[0] == 0.0 and res5[1] == 0 and res5[2] == "Recoverable", f"Test 5 failed: {res5}"

    print("ALL 5 UNIT TESTS PASSED!")

if __name__ == "__main__":
    run_tests()
