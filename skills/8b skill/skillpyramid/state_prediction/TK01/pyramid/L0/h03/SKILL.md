---
name: state-prediction-tk01-h03
description: |
  Skill: Valve Delta Rules for Observed Cases
---

### Skill: Valve Delta Rules for Observed Cases

**Supported Rules:**

1. **Valve V1 (A and B):**
   - **EQUAL (A == B):** Delta vector `[0, +1, 0, 0]`  
     *Example:* Trajectory H03, Step 3 (before: [6,6,8,3] → after: [6,7,8,3]).
   - **HIGH (A > B):** Delta vector `[+1, 0, 0, 0]`  
     *Example:* Trajectory H03, Step 6 (before: [7,6,10,2] → after: [8,6,11,2]).
   - **LOW (A < B):** Unresolved (no observed case).

2. **Valve V2 (B and C):**
   - **EQUAL (B == C):** Delta vector `[0, 0, +1, 0]`  
     *Example:* Trajectory H03, Step 1 (before: [5,6,6,3] → after: [5,6,7,3]).
   - **LOW (B < C):** Delta vector `[0, 0, +1, 0]`  
     *Example:* Trajectory H03, Step 4 (before: [6,6,8,3] → after: [6,6,9,2]).
   - **HIGH (B > C):** Unresolved (no observed case).

3. **Valve V3 (C and D):**
   - **HIGH (C > D):** Delta vector `[+1, 0, +1, 0]`  
     *Example:* Trajectory H03, Step 2 (before: [5,6,7,3] → after: [6,6,8,3]) and Step 5 (before: [6,6,9,2] → after: [7,6,10,2]).
   - **LOW (C < D):** Unresolved (no observed case).

**Unresolved Cases:**  
- **V1 LOW (A < B), V2 HIGH (B > C), V3 LOW (C < D)**: No data provided to infer rules.  
- **V3's delta vector includes non-connected tank A**, contradicting initial valve assignments, but required by observed data.

**Observations:**  
- The trajectory H03 demonstrates that opening a valve applies a fixed delta vector to all four tanks, not just the connected ones.  
- The delta vector for V3 when **HIGH (C > D)** includes a +1 change to **tank A**, despite V3 being assigned to C and D. This suggests the delta rules may involve cross-tank interactions not explicitly stated in the problem.  

**Note:** This skill is based on the given trajectory and does not generalize to untested cases.
