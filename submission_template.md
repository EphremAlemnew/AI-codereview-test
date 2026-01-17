# AI Code Review Assignment (Python)

## Candidate

- Name: Ephrem Alemnew
- Approximate time spent: 1 hour

---

# Task 1 — Average Order Value

## 1) Code Review Findings

### Critical bugs

- Incorrect average calculation: divides by total orders count instead of valid orders count
- Missing key validation: direct dictionary access without checking if keys exist

### Edge cases & risks

- Division by zero when orders list is empty
- KeyError when order dictionary missing "status" or "amount" keys
- Division by zero when all orders are cancelled

### Code quality / design issues

- No input validation or error handling
- Assumes all orders have required keys

## 2) Proposed Fixes / Improvements

### Summary of changes

- Fixed denominator to count only non-cancelled orders
- Added input validation using dict.get() method
- Added empty list and zero valid orders handling

### Corrected code

See `correct_task1.py`

> Note: The original AI-generated code is preserved in `task1.py`.

### Testing Considerations

If you were to test this function, what areas or scenarios would you focus on, and why?

- Empty orders list
- All orders cancelled
- Orders missing required keys
- Mixed valid and cancelled orders
- Orders with zero amounts

## 3) Explanation Review & Rewrite

### AI-generated explanation (original)

> This function calculates average order value by summing the amounts of all non-cancelled orders and dividing by the number of orders. It correctly excludes cancelled orders from the calculation.

### Issues in original explanation

- Claims it "correctly excludes cancelled orders" but actually includes them in denominator
- Doesn't mention lack of error handling or input validation

### Rewritten explanation

- This function attempts to calculate average order value but has a critical bug: it divides by total order count instead of valid order count, leading to incorrect results. It also lacks input validation and error handling.

## 4) Final Judgment

- Decision: Reject
- Justification: Critical calculation error produces wrong results, missing error handling could cause runtime crashes
- Confidence & unknowns: High confidence in issues identified, solution tested

---

# Task 2 — Count Valid Emails

## 1) Code Review Findings

### Critical bugs

- Overly simplistic email validation accepts invalid formats like "@", "test@", "@domain"

### Edge cases & risks

- No type checking for non-string inputs
- Accepts emails with multiple @ symbols
- No validation of local/domain parts

### Code quality / design issues

- Minimal validation logic
- No handling of edge cases or malformed input

## 2) Proposed Fixes / Improvements

### Summary of changes

- Added proper email format validation
- Added type checking for string inputs
- Ensured exactly one @ with content on both sides

### Corrected code

See `correct_task2.py`

> Note: The original AI-generated code is preserved in `task2.py`.

### Testing Considerations

If you were to test this function, what areas or scenarios would you focus on, and why?

- Invalid formats: "@", "test@", "@domain", "test@@domain"
- Non-string inputs: None, numbers, lists
- Valid emails: "test@domain.com"
- Empty list and mixed input types

## 3) Explanation Review & Rewrite

### AI-generated explanation (original)

> This function counts the number of valid email addresses in the input list. It safely ignores invalid entries and handles empty input correctly.

### Issues in original explanation

- Claims it "safely ignores invalid entries" but actually accepts many invalid email formats
- Overstates the robustness of the validation logic

### Rewritten explanation

- This function counts emails containing "@" but fails to properly validate email format, accepting invalid entries like "@" or "test@" as valid emails.

## 4) Final Judgment

- Decision: Request Changes
- Justification: Validation logic too weak, accepts clearly invalid email formats
- Confidence & unknowns: High confidence, straightforward validation issue

---

# Task 3 — Aggregate Valid Measurements

## 1) Code Review Findings

### Critical bugs

- Incorrect average calculation: divides by total count instead of valid values count
- No error handling for non-numeric values causing ValueError

### Edge cases & risks

- Division by zero when input list is empty
- Division by zero when all values are None
- Crashes on non-numeric string values

### Code quality / design issues

- No input validation or type checking
- Missing error handling for float conversion

## 2) Proposed Fixes / Improvements

### Summary of changes

- Fixed denominator to count only valid (non-None) values
- Added try-catch for non-numeric value handling
- Added empty input and zero valid values handling

### Corrected code

See `correct_task3.py`

> Note: The original AI-generated code is preserved in `task3.py`.

### Testing Considerations

If you were to test this function, what areas or scenarios would you focus on, and why?

- Empty list
- All None values
- Non-numeric strings
- Mixed valid numbers and None values
- Invalid data types (objects, lists)

## 3) Explanation Review & Rewrite

### AI-generated explanation (original)

> This function calculates the average of valid measurements by ignoring missing values (None) and averaging the remaining values. It safely handles mixed input types and ensures an accurate average

### Issues in original explanation

- Claims it "safely handles mixed input types" but actually crashes on non-numeric strings
- Says it "ensures accurate average" but uses wrong denominator

### Rewritten explanation

- This function attempts to calculate average of valid measurements but has critical flaws: uses total count instead of valid count for denominator and lacks error handling for non-numeric values.

## 4) Final Judgment

- Decision: Reject
- Justification: Critical calculation error and missing error handling cause incorrect results and potential crashes
- Confidence & unknowns: High confidence, tested edge cases thoroughly
