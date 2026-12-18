---
name: state-prediction-tk01-h12
description: |
  Skill: Valve Delta Rules Based on Comparison Cases
---

### Skill: Valve Delta Rules Based on Comparison Cases

**Supported Rules:**
1. **Valve V1 (A and B):**
   - **LOW (A < B):** Delta vector `[-1, +1, 0, 0]`  
     *Example:* From `[2,5,9,8]` to `[1,6,8,8]` (A decreases by 1, B increases by 1).
   - **Unresolved:** No data for **HIGH (A > B)** or **EQUAL (A == B)** cases.

2. **Valve V2 (B and C):**
   - **LOW (B < C):** Delta vector `[0, -1, +1, 0]`  
     *Example:* From `[2,6,8,9]` to `[2,5,9,8]` (B decreases by 1, C increases by 1).
   - **EQUAL (B == C):** Delta vector `[0, 0, +1, 0]`  
     *Example:* From `[0,7,7,8]` to `[0,7,8,8]` (C increases by 1).
   - **Unresolved:** No data for **HIGH (B > C)**.

3. **Valve V3 (C and D):**
   - **EQUAL (C == D):** Delta vector `[0, 0, 0, +1]`  
     *Example:* From `[2,6,8,8]` to `[2,6,8,9]` (D increases by 1).
   - **Unresolved:** No data for **LOW (C < D)** or **HIGH (C > D)**.

**Observations:**
- The trajectory provides evidence for **LOW** and **EQUAL** cases for V2 and V3, and **LOW** for V1.  
- **HIGH** cases for all valves remain untested.  
- All deltas are applied simultaneously to the four tanks, with non-connected tanks unchanged (e.g., V3 affects only C and D).  
- The rules are derived from the given steps, but no generalization to unobserved cases is possible.  

**Unresolved Cases:**
- **Valve V1 HIGH (A > B):** No examples in the trajectory.  
- **Valve V2 HIGH (B > C):** No examples in the trajectory.  
- **Valve V3 LOW (C < D) and HIGH (C > D):** No examples in the trajectory.  

**Applicability:**
- Use the rules for **LOW** and **EQUAL** cases as observed. For **HIGH** cases, predictions are untested and require further data.
