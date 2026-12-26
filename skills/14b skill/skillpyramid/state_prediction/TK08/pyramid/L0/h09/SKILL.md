---
name: state-prediction-tk08-h09
description: |
  Skill: Valve Action Effects Based on Observed Trajectory H09
---

### Skill: Valve Action Effects Based on Observed Trajectory H09

**Supported Rules:**
1. **V2 (B-C comparison):**  
   - If **B < C (LOW)**, opening V2 decreases **B by 1** (delta: `[0, -1, 0, 0]`).  
   - *Evidence:* Steps 1–3, 6, 8 (B reduced by 1 in all instances of B < C).

2. **V1 (A-B comparison):**  
   - If **A > B (HIGH)**, opening V1 increases **B by 1** (delta: `[0, +1, 0, 0]`).  
   - *Evidence:* Steps 4–5 (B increased by 1 when A was higher than B).

3. **V3 (C-D comparison):**  
   - If **C < D (LOW)**, opening V3 decreases **A and C by 1**, increases **D by 1** (delta: `[-1, 0, -1, +1]`).  
   - *Evidence:* Step 7 (A: 9→8, C:7→6, D:10→11 when C < D).

**Unresolved Cases:**  
- No evidence for **V1** (EQUAL, LOW), **V2** (HIGH, EQUAL), or **V3** (HIGH, EQUAL) scenarios.  
- The observed **V3** effect (A/C decrease, D increase) for C < D is novel and unexplained by valve assignments, but consistent with the data.

**Applicability:**  
- Rules apply only to the tested comparison cases. Other cases remain untested and require further observation.
