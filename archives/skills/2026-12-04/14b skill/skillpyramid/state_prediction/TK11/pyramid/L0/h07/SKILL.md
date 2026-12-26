---
name: state-prediction-tk11-h07
description: |
  Skill: Valve Action Rules from Trajectory H07
---

### Skill: Valve Action Rules from Trajectory H07

**Observed Rules:**  
- **V1 (A-B):** When A < B (LOW), A increases by 1, B decreases by 1, and D increases by 1.  
  - *Evidence:* Step 1 of H07: `[8,9,4,9]` → `[9,8,4,10]` (A: +1, B: -1, D: +1).  

- **V2 (B-C):** When B > C (HIGH), D decreases by 1.  
  - *Evidence:* Steps 2–6 of H07 (e.g., `[9,8,4,10]` → `[9,8,4,9]`, `[9,8,4,8]`, etc.).  

- **V3 (C-D):** When C < D (LOW), B increases by 1.  
  - *Evidence:* Step 4 of H07: `[9,8,4,8]` → `[9,9,4,8]` (B: +1).  

**Unresolved Cases:**  
- No observations for V1 (EQUAL, HIGH), V2 (EQUAL), or V3 (EQUAL, HIGH). These remain untested and could have alternative effects.  

**Applicability:**  
- The rules apply to the observed comparison states in H07. Other scenarios require further validation.  

**Note:** Trajectory H07 confirms the above rules but does not rule out variations for untested comparison cases.
