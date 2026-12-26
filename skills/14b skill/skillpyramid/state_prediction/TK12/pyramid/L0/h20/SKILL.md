---
name: state-prediction-tk12-h20
description: |
  Skill: Valve Operation Effects Based on Tank Comparisons
---

### Skill: Valve Operation Effects Based on Tank Comparisons

**Supported Rules:**
1. **V2 (B-C Valve):** When B is **LOW** compared to C (B < C), the change vector is `[0, 0, +1, -1]`.  
   - Observed in steps: H20 (steps 1, 3, 5, 6).  
   - Example: `[7,6,10,5]` → `[7,6,11,4]` (B=6 < C=10).

2. **V3 (C-D Valve):** When C is **HIGH** compared to D (C > D), the change vector is `[0, +1, -1, 0]`.  
   - Observed in steps: H20 (steps 2, 4).  
   - Example: `[7,6,11,4]` → `[7,7,10,4]` (C=11 > D=4).

3. **V1 (A-B Valve):** When A is **LOW** compared to B (A < B), the change vector is `[-1, 0, +1, 0]`.  
   - Observed in step: H20 (step 8).  
   - Example: `[7,8,13,0]` → `[6,8,14,0]` (A=7 < B=8).

**Unresolved Cases:**
- **EQUAL comparisons** (e.g., B=C, C=D, A=B) are untested in this trajectory. No evidence rules them out, but their effects remain unknown.  
- **HIGH comparisons for V2 (B > C)** and **LOW comparisons for V3 (C < D)** are not observed here.  

**Trajectory Evidence:**  
- H20 steps confirm the above rules apply when comparisons are LOW for V2/V1 and HIGH for V3.  
- No contradictions in observed transitions.  

**Conclusion:**  
Apply the inferred change vectors for V1, V2, and V3 based on tank comparisons. Avoid assuming EQUAL or unobserved comparison cases.
