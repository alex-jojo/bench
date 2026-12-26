---
name: state-prediction-tk04-h02
description: |
  Skill: Valve Action Rules from Trajectory H02
---

### Skill: Valve Action Rules from Trajectory H02

**Observed Rules:**

1. **V1 (A-B):**  
   - **LOW (A < B):** `[0, +1, 0, 0]` (e.g., step 1: A=5, B=6 → B increases by 1).  
   - **EQUAL (A == B):** `[-1, 0, +1, 0]` (e.g., steps 3 and 5: A and B equal → A decreases by 1, C increases by 1).  
   - **Untested:** HIGH (A > B) case.

2. **V2 (B-C):**  
   - **HIGH (B > C):** `[+1, -1, +1, 0]` (e.g., step 2: B=7, C=2 → A increases by 1, B decreases by 1, C increases by 1).  
   - **EQUAL (B == C):** `[0, +1, +1, 0]` (e.g., step 6: B=5, C=5 → B and C increase by 1).  
   - **Untested:** LOW (B < C) case.

3. **V3 (C-D):**  
   - **HIGH (C > D):** `[0, -1, 0, +1]` (e.g., step 4: C=4, D=2 → B decreases by 1, D increases by 1).  
   - **Untested:** EQUAL (C == D) and LOW (C < D) cases.

**Applicability:**  
- Rules are confirmed by trajectory H02’s successful outcome (`reward: 1`).  
- Unresolved cases (e.g., V1 HIGH, V2 LOW, V3 EQUAL/LOW) remain untested and require further evidence.  

**Caveat:** A single trajectory cannot establish universal rules. Alternative explanations for untested cases are possible.
