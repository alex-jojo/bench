---
name: state-prediction-tk03-h20
description: |
  Skill Output
---

### Skill Output

**Supported Rules:**
- **V3 (C, D):**  
  - **EQUAL** (C = D): Delta vector `[-1, 0, -1, 0]`  
  - **LOW** (C < D): Delta vector `[-1, 0, 0, 0]`  
- **V1 (A, B):**  
  - **LOW** (A < B): Delta vector `[0, +1, 0, 0]`  
- **V2 (B, C):**  
  - **HIGH** (B > C): Delta vector `[0, 0, +1, 0]`  

**Applicability:**
- Rules are derived from trajectory steps where valves are opened, with delta vectors applied to all four tanks based on comparison cases.  
- **Unresolved Cases:**  
  - **V3 (LOW):** Step 3 shows no change (delta `[0, 0, 0, 0]`) despite the comparison being LOW, conflicting with Step 2’s delta `[-1, 0, 0, 0]`.  
  - **V1 (LOW):** Step 6 shows no change (delta `[0, 0, 0, 0]`) despite the comparison being LOW, conflicting with Step 4’s delta `[0, +1, 0, 0]`.  
  - **V2 (HIGH):** Step 8 shows no change (delta `[0, 0, 0, 0]`) despite the comparison being HIGH, conflicting with Step 7’s delta `[0, 0, +1, 0]`.  

**Untested Possibilities:**  
- **V3 (EQUAL):** The delta vector `[-1, 0, -1, 0]` may not consistently apply across all EQUAL comparisons.  
- **V1 (LOW):** The delta vector `[0, +1, 0, 0]` may not always trigger.  
- **V2 (HIGH):** The delta vector `[0, 0, +1, 0]` may not consistently apply.  

**Evidence Rules Out:**  
- **V3 (LOW):** A delta of `[-1, 0, 0, 0]` is inconsistent with Step 3’s no-change outcome.  
- **V1 (LOW):** A delta of `[0, +1, 0, 0]` is inconsistent with Step 6’s no-change outcome.  
- **V2 (HIGH):** A delta of `[0, 0, +1, 0]` is inconsistent with Step 8’s no-change outcome.  

**Conclusion:**  
The rules are derived from specific steps, but inconsistencies exist in untested scenarios. Further trajectories are needed to validate or refine the rules.
