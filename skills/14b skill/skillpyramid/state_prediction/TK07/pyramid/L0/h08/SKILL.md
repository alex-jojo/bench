---
name: state-prediction-tk07-h08
description: |
  Skill: Valve Action Rules from Trajectory H08
---

### Skill: Valve Action Rules from Trajectory H08

**Observed Rules:**
1. **V1 (A-B valve):**  
   - **If A < B (LOW):** Decrease B by 1.  
     *Evidence:* Step 2 (before [8,11,4,3] → after [8,10,4,3]) and Step 7 (before [8,10,0,3] → after [8,9,0,3]).

2. **V2 (B-C valve):**  
   - **If B > C (HIGH):** Decrease C by 1.  
     *Evidence:* Steps 3–6 (repeatedly lowering C from 4 → 3 → 2 → 1 → 0).

3. **V3 (C-D valve):**  
   - **If C = D (EQUAL):** Increase B and C by 1 each.  
     *Evidence:* Step 1 (before [8,10,3,3] → after [8,11,4,3]).

**Unresolved Cases:**  
- No evidence for V1 in EQUAL or HIGH cases.  
- No evidence for V2 in EQUAL or LOW cases.  
- No evidence for V3 in HIGH or LOW cases.  

**Applicability:**  
These rules apply to the observed comparison cases in H08. Other scenarios (e.g., V2 when B = C) remain untested.
