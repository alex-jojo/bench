---
name: state-prediction-tk03-h15
description: |
  Skill: Valve Behavior Based on Tank Level Comparisons with Reused Adjustment Logic
---

### Skill: Valve Behavior Based on Tank Level Comparisons

**Rules Extracted from Trajectory H15:**

1. **Valve V1 (A and B):**  
   - When **A > B (HIGH)**:  
     [reuse skill: valve-comparison-adjustment | when: V1 HIGH | provides: A+1, B unchanged]  
     - *Observed in steps 1, 2, 3, 4, 5 (e.g., A=9→10, B=8→8).*  
   - **Unresolved:** Behavior when **A < B (LOW)** or **A = B (EQUAL)** is not tested in the trajectory.  

2. **Valve V2 (B and C):**  
   - When **B < C (LOW)**:  
     [reuse skill: valve-comparison-adjustment | when: V2 LOW | provides: B-1, C+1]  
     - *Observed in step 6 (B=8→7, C=9→10).*  
   - **Unresolved:** Behavior when **B > C (HIGH)** or **B = C (EQUAL)** is not tested.  

3. **Valve V3 (C and D):**  
   - When **C > D (HIGH)**:  
     [reuse skill: valve-comparison-adjustment | when: V3 HIGH | provides: C-1, D unchanged]  
     - *Observed in step 1 (C=10→9, D=7→7).*  
   - **Unresolved:** Behavior when **C < D (LOW)** or **C = D (EQUAL)** is not tested.  

**Key Observations:**  
- All changes occur **simultaneously** for connected tanks.  
- Tank levels are clamped at **zero** if negative (not observed in this trajectory).  
- The trajectory **fails to reach the goal** ([11,6,10,7]) due to overuse of V1 (A exceeds target) and failure to reduce B.  

**Unresolved Cases:**  
- The effect of **EQUAL comparisons** (e.g., A = B, B = C, C = D) is **not determined** by the given data.  
- **LOW comparisons** for V1 and **HIGH comparisons** for V2/V3 remain untested.  

**Applicability:**  
This skill applies to **V1, V2, V3** as described, but **only for the observed comparison cases**. Other scenarios require further experimentation.  

**Citations:**  
- Trajectory H15: Steps 1, 6, and the initial/final states.
