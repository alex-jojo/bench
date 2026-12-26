---
name: state-prediction-tk01-h14
description: |
  Skill: Valve Action Effects Based on Comparison Cases
---

### Skill: Valve Action Effects Based on Comparison Cases

**Observed Rules:**
1. **V2 (B & C) in HIGH case (B > C):**  
   - Delta: `[0, +1, 0, +1]`  
   - **Applicability:** When B > C, opening V2 increases B and D by 1.  
   - **Evidence:** Trajectory H14 steps 2–7 (e.g., `[8,10,6,11]` → `[8,11,6,12]`).

2. **V3 (C & D) in LOW case (C < D):**  
   - Delta: `[-1, 0, -1, +1]`  
   - **Applicability:** When C < D, opening V3 decreases A and C by 1, increases D by 1.  
   - **Evidence:** Trajectory H14 step 1 (`[9,10,7,10]` → `[8,10,6,11]`).

**Unresolved Cases:**  
- **V2 in EQUAL (B = C) or LOW (B < C):** No data in H14; effects unknown.  
- **V3 in HIGH (C > D) or EQUAL (C = D):** Not tested in H14.  

**Note:** The observed deltas for V3 (e.g., A decreasing) seem unrelated to its assigned tanks (C & D), but they align with the trajectory data. Future testing is needed to validate or refine these rules.
