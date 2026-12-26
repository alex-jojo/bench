---
name: state-prediction-tk10-h15
description: |
  Skill: Valve Action Effects Based on Tank Comparisons
---

### Skill: Valve Action Effects Based on Tank Comparisons

**Observed Rules from Trajectory H15:**

1. **V1 (A-B Valve):**  
   - **HIGH (A > B):**  
     - Δ = `[+1, 0, -1, +1]`  
     - *Example:* Steps 1–3 (before: [4,2,4,3] → after: [5,2,3,4], etc.).  

2. **V2 (B-C Valve):**  
   - **HIGH (B > C):**  
     - Δ = `[+1, -1, 0, -1]`  
     - *Example:* Steps 4, 6 (before: [7,2,1,6] → after: [8,1,1,5], etc.).  
   - **EQUAL (B = C):**  
     - Δ = `[0, 0, 0, +1]`  
     - *Example:* Step 7 (before: [10,0,0,5] → after: [10,0,0,6]).  

3. **V3 (C-D Valve):**  
   - **LOW (C < D):**  
     - Δ = `[0, 0, 0, -1]`  
     - *Example:* Step 8 (before: [10,0,0,6] → after: [10,0,0,5]).  

**Unresolved Cases:**  
- V1's behavior for **EQUAL (A = B)** or **LOW (A < B)** is untested.  
- V2's behavior for **LOW (B < C)** is untested.  
- V3's behavior for **HIGH (C > D)** or **EQUAL (C = D)** is untested.  

**Applicability:**  
- The observed rules apply to the specific comparison cases seen in H15.  
- Other scenarios (e.g., V1 on EQUAL, V2 on LOW) require further evidence to confirm.  

**Evidence:**  
- Trajectory H15 confirms the rules for V1 (HIGH), V2 (HIGH, EQUAL), and V3 (LOW).  
- No contradictions found in the tested cases.  

**Note:** A single trajectory cannot establish universal rules, but these patterns are supported by the provided data.
