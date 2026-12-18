---
name: state-prediction-tk04-h19
description: |
  Skill: Valve Delta Rules Based on Comparison Cases
---

### Skill: Valve Delta Rules Based on Comparison Cases

**Supported Rules:**
1. **Valve V1 (A-B connection):**
   - **Comparison Case: LOW (A < B)** → Delta vector: `[0, +1, 0, 0]` (B increases by 1, others unchanged).
   - **Applicability:** Observed in step 2 (initial [3,8,11,8] → [3,9,11,8]).

2. **Valve V2 (B-C connection):**
   - **Comparison Case: LOW (B < C)** → Delta vector: `[0, 0, 0, +1]` (D increases by 1, others unchanged).
   - **Applicability:** Observed in steps 1, 3, 4, 5 (e.g., [3,8,11,7] → [3,8,11,8]).

3. **Valve V3 (C-D connection):**
   - **Comparison Case: EQUAL (C = D)** → Delta vector: `[0, 0, 0, +1]` (D increases by 1, others unchanged).
   - **Applicability:** Observed in step 6 ([3,9,11,11] → [3,9,11,12]).

**Unresolved Cases:**
- **V1 HIGH (A > B)** or **EQUAL (A = B)**: No data from the trajectory.
- **V2 HIGH (B > C)** or **EQUAL (B = C)**: No data from the trajectory.
- **V3 LOW (C < D)**: No data from the trajectory.

**Observations:**
- The trajectory shows that opening valves in specific comparison cases consistently increases the "right" tank (e.g., D for V2/V3) by 1 when the comparison is LOW or EQUAL. However, the exact mechanism (e.g., why D increases for V2) is not explained by the rules.
- The final state ([3,10,11,12]) does not match the goal ([3,10,11,11]), indicating the budget was exhausted before achieving the target. This does not invalidate the observed rules but highlights the need for further testing.

**Note:** This skill applies only to the observed cases. Other scenarios (e.g., V1 HIGH, V2 EQUAL) remain untested and could behave differently.
