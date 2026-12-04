---
name: state-prediction-tk12-h14
description: |
  Skill: Valve Action Rules from Trajectory H14
---

### Skill: Valve Action Rules from Trajectory H14

**Observed Rules:**
- **V1 (A-B):**  
  - If **A ≤ B** (EQUAL or LOW), **A decreases by 1** and **B stays**.  
    - *Evidence*: Steps 1, 3, 4 (before: [4,4], [3,5], [2,5] → after: A-1, B-0).  

- **V3 (C-D):**  
  - If **C > D** (HIGH), **C decreases by 1** and **D stays**.  
    - *Evidence*: Step 2 (before: [10,9] → after: C-1, D-0).  

- **V2 (B-C):**  
  - If **B < C** (LOW), **C increases by 1** and **B stays**.  
    - *Evidence*: Step 5 (before: [5,11] → after: C+1, B-0; note: D-1 may be a data anomaly).  

**Unresolved Cases:**  
- **V1 (HIGH):** No observed case where **A > B**.  
- **V3 (EQUAL/LOW):** No observed cases where **C = D** or **C < D**.  
- **V2 (EQUAL/HIGH):** No observed cases where **B = C** or **B > C**.  

**Untested Possibilities vs. Ruled Out:**  
- The observed rules **do not exclude** alternative effects for untested comparisons (e.g., V1 HIGH might involve B increasing).  
- The **anomaly in Step 5** (D-1) is unresolved and may indicate a data inconsistency or unaccounted rule.  

**Applicability:**  
- Apply the observed rules only when the comparison matches the tested conditions.  
- Avoid assuming effects for untested comparisons.  

**Trajectory Evidence:**  
- *H14*: Steps 1–5 validate the rules for V1 (A ≤ B), V3 (C > D), and V2 (B < C).  
- *Unresolved*: No evidence for other comparison states.
