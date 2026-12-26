---
name: state-prediction-tk12-h13
description: |
  Skill: Valve Action Rules from Trajectory H13
---

### Skill: Valve Action Rules from Trajectory H13

**Observed Rules:**

1. **V3 (C-D comparison):**
   - **HIGH (C > D):** `[0, +1, -1, 0]`  
     *Example: Step 1: [9,8,5,4] → [9,9,4,4].*
   - **EQUAL (C = D):** `[0, 0, +1, 0]`  
     *Example: Step 2: [9,9,4,4] → [9,9,5,4].*

2. **V1 (A-B comparison):**
   - **EQUAL (A = B):** `[-1, 0, 0, 0]`  
     *Example: Step 3: [9,9,5,4] → [8,9,5,4].*
   - **LOW (A < B):** `[-1, 0, +1, 0]`  
     *Example: Step 6: [8,10,5,4] → [7,10,6,4].*

**Unresolved Cases:**
- **V1 (HIGH, A > B):** No observed data; behavior unknown.
- **V3 (LOW, C < D):** No observed data; behavior unknown.
- **V2:** No observed actions; rules undetermined.

**Trajectory Evidence:**
- **H13** confirms the above rules for V1 (EQUAL/LOW) and V3 (HIGH/EQUAL).  
- No contradictions in the observed steps.  
- Other possibilities (e.g., V1 HIGH, V3 LOW) remain untested.  

**Application Guidance:**  
Apply the observed rules for V1 and V3 when their respective comparison cases match the observed conditions. Avoid assuming rules for untested scenarios (e.g., V2, V1 HIGH, V3 LOW).
