---
name: state-prediction-tk12-h15
description: |
  **Skill Output:**
---

**Skill Output:**

The observed trajectory establishes the following rules for valve actions based on comparison cases:

1. **Valve V1 (A/B):**  
   - **Comparison: HIGH (A > B)** → Delta: `[-1, 0, +1, -1]`  
     *Example:* When A > B, A decreases by 1, B stays the same, C increases by 1, D decreases by 1.

2. **Valve V2 (B/C):**  
   - **Comparison: LOW (B < C)** → Delta: `[0, 0, +1, -1]`  
     *Example:* When B < C, C increases by 1, D decreases by 1 (B and C are unchanged).

3. **Valve V3 (C/D):**  
   - **Comparison: HIGH (C > D)** → Delta: `[0, +1, -1, 0]`  
     *Example:* When C > D, B increases by 1, C decreases by 1 (C and D are unchanged).

**Unresolved Cases:**  
- Rules for **EQUAL** comparisons (A = B, B = C, C = D) are not tested in the trajectory and cannot be inferred.  
- Rules for **HIGH** comparisons in V2 (B > C) and **LOW** comparisons in V3 (C < D) are untested and require additional data.  

**Evidence:**  
- Trajectory ID "H15" confirms the rules for V1 (HIGH), V2 (LOW), and V3 (HIGH).  
- All deltas are applied simultaneously, with tank values clamped to zero if negative.  

**Conclusion:**  
The trajectory supports the three rules above but leaves other comparison cases unresolved. Future steps must test additional scenarios to complete the rule set.
