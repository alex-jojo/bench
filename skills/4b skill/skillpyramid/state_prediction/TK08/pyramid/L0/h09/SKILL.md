---
name: state-prediction-tk08-h09
description: |
  **Skill Output:**
---

**Skill Output:**  
The observed trajectory establishes the following rules for valve effects based on tank comparisons:  

1. **V1 (A and B):**  
   - If **A > B** (HIGH), **B increases by 1**.  
   - If **A < B** (LOW), **B decreases by 1**.  
   - If **equal**, no change.  

2. **V2 (B and C):**  
   - If **B < C** (LOW), **B decreases by 1**.  
   - If **B > C** (HIGH), **C increases by 1**.  
   - If **equal**, no change.  

3. **V3 (C and D):**  
   - If **C < D** (LOW), **C decreases by 1** and **D increases by 1**.  
   - If **C > D** (HIGH), **D increases by 1**.  
   - If **equal**, no change.  

**Applicability:**  
- These rules are derived from the trajectory steps (e.g., V2 reducing B when B < C, V3 lowering C when C < D).  
- **Unresolved cases:**  
  - V2's effect when **B > C** (HIGH) is untested.  
  - V3's effect when **C > D** (HIGH) is untested.  
  - V1's effect when **A = B** (EQUAL) is untested.  

**Unverified Possibilities:**  
- The rules for **HIGH** comparisons (e.g., B > C for V2, C > D for V3) are not confirmed by the trajectory.  
- The EQUAL case for V1, V2, or V3 could have different effects, but the trajectory does not include such scenarios.  

**Evidence:**  
- Trajectory ID: **H09**.  
- Steps confirm the rules for **LOW** comparisons (V1, V2, V3) and **HIGH** for V2 and V3 in specific cases.  

**Note:** The skill assumes the rules hold for all comparisons, but untested cases remain as alternatives.
