---
name: state-prediction-tk04-h11
description: |
  Skill: Valve Delta Rules and Observations
---

### Skill: Valve Delta Rules and Observations

**Supported Rules:**
1. **Valve V2 (B-C):**
   - **HIGH (B > C):** Delta = [1, -1, +1, 0]  
     *Example: [4,3,2,3] → [5,2,3,3] (A↑1, B↓1, C↑1, D→)*  
   - **LOW (B < C):** Delta = [0, 0, 0, +1]  
     *Example: [7,2,3,3] → [7,2,3,4] (D↑1)*  
   - **EQUAL (B = C):** Untested.

2. **Valve V1 (A-B):**
   - **HIGH (A > B):** Delta = [1, 0, -1, +1]  
     *Example: [5,2,3,3] → [6,2,2,4] (A↑1, C↓1, D↑1)*  
   - **LOW (A < B):** Untested.

3. **Valve V3 (C-D):**
   - **LOW (C < D):** Delta = [1, 0, +1, -1]  
     *Example: [6,2,2,4] → [7,2,3,3] (A↑1, C↑1, D↓1)*  
   - **HIGH (C > D):** Untested.

**Observations:**
- **Valve V2** affects **A** and **D** in specific cases, even though it connects **B** and **C**.  
- **Valve V1** and **V3** also alter **A** and **D** during their respective actions, suggesting non-local effects.  
- **Unresolved Cases:**  
  - **V2 EQUAL**, **V1 LOW**, **V3 HIGH** are untested.  
  - **V1** and **V3** may have symmetric rules (e.g., V1 LOW might involve A↓1, B↑1, C↑1, D↓1).  
- **Trajectory H11** failed (reward 0) due to **budget exhaustion** (4 steps used) and **goal not reached** (final state [7,2,3,4] vs. goal [8,1,2,5]).  

**Notes:**  
- The rules derived from this trajectory are **context-specific** and may not generalize to other scenarios.  
- **Untested possibilities** (e.g., V2 EQUAL) remain valid until contradicted by additional data.  
- The **budget constraint** (4 steps) limits the ability to explore all possible valve combinations.
