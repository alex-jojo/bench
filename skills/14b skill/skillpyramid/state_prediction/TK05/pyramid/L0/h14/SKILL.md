---
name: state-prediction-tk05-h14
description: |
  Provisional Skill for Valve Actions
---

### Provisional Skill for Valve Actions

**Observed Rules from Trajectory H14:**

1. **V1 (A-B comparison):**  
   - When **A is LOW** compared to B (A < B), opening V1 results in:  
     - **A decreases by 1**, **C increases by 1**, **B and D remain unchanged**.  
     - *Evidence:* Steps 1–3 of H14 show consistent changes `[A-1, B0, C+1, D0]` when A < B.  

2. **V3 (C-D comparison):**  
   - When **C is HIGH** compared to D (C > D), opening V3 results in:  
     - **B decreases by 1**, **D decreases by 1**, **A and C remain unchanged**.  
     - *Evidence:* Steps 4 and 7 of H14 show consistent changes `[A0, B-1, C0, D-1]` when C > D.  

**Unresolved Cases:**  
- **V1** (EQUAL or HIGH comparisons for A-B) and **V3** (EQUAL or LOW comparisons for C-D) are **untested** in this trajectory. No evidence rules them out.  
- The observed changes are specific to the tested comparison states and may vary for other cases.  

**Applicability:**  
- Use the above rules when the valve's assigned tanks match the observed comparison (e.g., V1 for A < B, V3 for C > D).  
- Avoid assuming these rules apply to untested comparison states (e.g., V1 for A ≥ B, V3 for C ≤ D).  

**Trajectory Support:**  
- Confirmed by H14 steps 1–3 (V1 LOW) and steps 4,7 (V3 HIGH).
