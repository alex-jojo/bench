---
name: state-prediction-tk07-h10
description: |
  Skill: Valve Action Rules from Trajectory H10
---

### Skill: Valve Action Rules from Trajectory H10

**Supported Rules:**
- **V3 (C-D comparison):**
  - **LOW (C < D):** `[0, -1, 0, 0]` (B decreases by 1, others unchanged).  
    *Observed in step 1: [10,3,7,8] → [10,2,7,8].*
  - **EQUAL (C = D):** `[0, +1, +1, 0]` (B and C increase by 1).  
    *Observed in step 3: [10,1,8,8] → [10,2,9,8].*
  - **HIGH (C > D):** `[+1, -1, +1, 0]` (A and C increase by 1, B decreases by 1).  
    *Observed in step 4: [10,2,9,8] → [11,1,10,8].*

- **V1 (A-B comparison):**
  - **HIGH (A > B):** `[0, -1, +1, 0]` (B decreases by 1, C increases by 1).  
    *Observed in step 2: [10,2,7,8] → [10,1,8,8].*

**Unresolved Cases:**
- Rules for **V2** (B-C comparison) are **untested** in this trajectory.
- Other comparison cases for **V1** (EQUAL/LOW) and **V3** (untested scenarios) remain **unverified**.

**Evidence:**  
Trajectory H10 confirms the above rules for V1 and V3. No contradictions observed. Alternative explanations (e.g., valve-specific rules for other comparisons) are not ruled out but require further testing.
