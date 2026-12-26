---
name: state-prediction-tk08-h20
description: |
  Skill: Valve Action Rules from Observed Trajectory H20
---

### Skill: Valve Action Rules from Observed Trajectory H20

**Supported Rules:**
1. **V1 (A-B)**:  
   - **LOW (A < B)** → `[0, -1, 0, +1]` (B decreases by 1, D increases by 1).  
   - Observed in steps 3–4 (before [7,10,4,5] → [7,9,4,6] and [7,9,4,6] → [7,8,4,7]).

2. **V2 (B-C)**:  
   - **HIGH (B > C)** → `[-1, +1, -1, 0]` (A decreases by 1, B increases by 1, C decreases by 1).  
   - Observed in steps 1–2 (before [9,8,6,5] → [8,9,5,5] and [8,9,5,5] → [7,10,4,5]).

3. **V3 (C-D)**:  
   - **LOW (C < D)** → `[-1, 0, -1, +1]` (A decreases by 1, C decreases by 1, D increases by 1).  
   - Observed in steps 5–6 (before [7,8,4,7] → [6,8,3,8] and [6,8,3,8] → [5,8,2,9]).

**Unresolved Cases:**  
- No evidence for **V1 in HIGH (A > B)**, **V2 in EQUAL (B = C)**, or **V3 in HIGH (C > D)**. These remain untested and cannot be ruled out.  
- The observed rules are specific to the comparison cases and valves in trajectory H20. Generalization to other scenarios requires further validation.  

**Citations:**  
- Trajectory H20 steps 1–2 (V2 HIGH), 3–4 (V1 LOW), 5–6 (V3 LOW).  
- All changes applied simultaneously with non-negative clamping (e.g., A ≥ 0).
