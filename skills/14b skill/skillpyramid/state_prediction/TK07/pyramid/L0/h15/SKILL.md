---
name: state-prediction-tk07-h15
description: |
  Skill: Valve Action Rules from Observed Trajectory H15
---

### Skill: Valve Action Rules from Observed Trajectory H15

**Supported Rules:**
1. **V1 (A-B comparison):**  
   - If **A < B (LOW)**, apply delta `[0, -1, 0, 0]` (decrease B by 1).  
   - Observed in steps 1, 2, 7.  

2. **V2 (B-C comparison):**  
   - If **B < C (LOW)**, apply delta `[-1, +1, -1, 0]` (decrease A and C by 1, increase B by 1).  
   - Observed in steps 3, 5, 6.  

3. **V3 (C-D comparison):**  
   - If **C > D (HIGH)**, apply delta `[+1, -1, +1, 0]` (increase A and C by 1, decrease B by 1).  
   - Observed in steps 4, 8.  

**Unresolved Cases:**  
- **V1 (EQUAL, HIGH):** No data from this trajectory.  
- **V2 (EQUAL, HIGH):** No data from this trajectory.  
- **V3 (EQUAL, LOW):** No data from this trajectory.  

**Observations:**  
- The trajectory confirms the delta rules for **V1-LOW**, **V2-LOW**, and **V3-HIGH**.  
- Other cases (e.g., V1 when A ≥ B) remain untested and cannot be inferred from this data.  

**Caveat:**  
- A single trajectory cannot establish universal rules (e.g., "V1 always reduces B by 1 when A < B"). Alternative explanations (e.g., different deltas for unobserved cases) are possible.  

**Trajectory ID:** H15.
