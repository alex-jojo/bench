---
name: state-prediction-tk08-h11
description: |
  **Skill Output:**
---

**Skill Output:**  
Based on trajectory H11, the following rules are established for valve effects:  

1. **V1 (A/B):**  
   - If **A > B (HIGH)**: A remains unchanged, B increases by 1.  
   - If **A < B (LOW)**: A remains unchanged, B decreases by 1.  
   *(Observed in steps 1 and 4.)*  

2. **V2 (B/C):**  
   - If **B > C (HIGH)**: B increases by 1, C decreases by 1.  
   *(Observed in step 3.)*  
   - **Un-tested case**: If **B < C (LOW)**, no data available.  

3. **V3 (C/D):**  
   - If **C < D (LOW)**: C decreases by 1, D increases by 1.  
   *(Observed in step 2.)*  
   - **Un-tested case**: If **C > D (HIGH)**, no data available.  

**Unresolved Cases:**  
- For V2 and V3, the effects when the comparison is **HIGH** (opposite of the observed cases) remain untested.  
- The trajectory H11’s final state [4,4,1,9] does not reach the goal [5,3,0,9], but individual steps followed correct valve logic.  

**Notes:**  
- All changes apply simultaneously to the assigned tanks.  
- Negative values are clamped to zero.  
- Trajectory H11 confirms rules for V1, V2 (HIGH), and V3 (LOW) but leaves other scenarios unverified.
