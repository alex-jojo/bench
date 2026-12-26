---
name: state-prediction-tk02-h01
description: |
  Skill: Valve Effect Rules Based on Comparison
---

### Skill: Valve Effect Rules Based on Comparison

**Supported Rules**  
1. **Valve V1 (A and B):**  
   - **HIGH (A > B):**  
     - A decreases by 1, B unchanged, C decreases by 1, D increases by 1.  
     - *Observed in trajectory H01, step 2.*  
   - **EQUAL (A = B):**  
     - A increases by 1, B unchanged, C unchanged, D decreases by 1.  
     - *Observed in trajectory H01, step 4.*  
   - **LOW (A < B):**  
     - Untested; no evidence in the trajectory.  

2. **Valve V2 (B and C):**  
   - **LOW (B < C):**  
     - A decreases by 1, B increases by 1, D increases by 1.  
     - *Observed in trajectory H01, step 1.*  
   - **EQUAL (B = C):**  
     - A decreases by 1, B unchanged, C increases by 1, D unchanged.  
     - *Observed in trajectory H01, step 3.*  
   - **HIGH (B > C):**  
     - Untested; no evidence in the trajectory.  

3. **Valve V3 (C and D):**  
   - **EQUAL (C = D):**  
     - A decreases by 1, B decreases by 1, C increases by 1, D unchanged.  
     - *Observed in trajectory H01, step 3.*  
   - **HIGH (C > D):**  
     - C increases by 1, D unchanged.  
     - *Observed in trajectory H01, step 5.*  
   - **LOW (C < D):**  
     - Untested; no evidence in the trajectory.  

**Applicability**  
- Rules are derived from the trajectory H01, where each valve's effect was observed under specific comparisons.  
- Changes apply simultaneously to all four tanks, with adjustments based on the comparison of the valve's assigned tanks.  

**Unresolved Cases**  
- **LOW comparisons** for V1, V2, and V3 are untested.  
- **HIGH comparisons** for V1 and V2 are untested.  
- **LOW comparisons** for V3 (C < D) are untested.  

**Observations**  
- The trajectory confirms that opening a valve adjusts all four tanks, with the exact changes determined by the comparison of its assigned tanks.  
- The skill is limited to the observed cases in H01 and cannot generalize to untested scenarios.  

**Citations**  
- Trajectory H01: Steps 1–5 provide evidence for the supported rules.
