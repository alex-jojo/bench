---
name: state-prediction-tk08-h13
description: |
  Skill: Valve Action and Water Level Changes
---

### Skill: Valve Action and Water Level Changes

**Established Rules:**
1. **V1 (A-B):**
   - **LOW (A < B):** `[-0, -1, 0, +1]`  
     *Observed in H13 steps 2 and 4.*  
     *Example: A=2, B=6 → A stays, B decreases, D increases.*
   - **EQUAL (A == B):** `[+1, -1, -1, 0]`  
     *Observed in H13 step 6.*  
     *Example: A=3, B=3 → A increases, B decreases, C decreases.*

2. **V2 (B-C):**
   - **EQUAL (B == C):** `[-1, -1, 0, 0]`  
     *Observed in H13 step 1.*  
     *Example: B=7, C=7 → B decreases, A decreases.*
   - **LOW (B < C):** `[0, -1, 0, 0]`  
     *Observed in H13 step 5.*  
     *Example: B=4, C=7 → B decreases.*

3. **V3 (C-D):**
   - **EQUAL (C == D):** `[+1, 0, 0, 0]`  
     *Observed in H13 step 3.*  
     *Example: C=7, D=7 → A increases.*

**Unresolved Cases:**
- **V1 (A-B) HIGH (A > B):** No evidence from H13.
- **V2 (B-C) HIGH (B > C):** No evidence from H13.
- **V3 (C-D) LOW (C < D) or HIGH (C > D):** No evidence from H13.

**Conclusion:**  
The trajectory confirms specific delta vectors for V1 (LOW/EQUAL), V2 (EQUAL/LOW), and V3 (EQUAL). Unobserved cases (e.g., V1 HIGH, V3 LOW/HIGH) remain untested and require further validation.
