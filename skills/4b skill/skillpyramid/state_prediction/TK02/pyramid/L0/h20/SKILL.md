---
name: state-prediction-tk02-h20
description: |
  **Skill Output:**
---

**Skill Output:**  
The rules for valves V1 and V2 are inferred from trajectory H20.  

1. **V1 (A/B):**  
   - **Comparison: EQUAL** (A = B) → **Delta vector**: `[+1, 0, 0, -1]`  
     - Applied in steps 1 and 3 (before: [5,5,2,3] → after: [6,5,2,2]; and [5,5,2,2] → [6,5,2,1]).  

2. **V2 (B/C):**  
   - **Comparison: HIGH** (B > C) → **Delta vector**: `[-1, 0, 0, 0]`  
     - Applied in steps 2, 4–7 (before: [6,5,2,2] → [5,5,2,2]; and subsequent steps reducing B by 1 each time).  

**Unresolved Cases:**  
- **V1** in **HIGH** (A > B) or **LOW** (B > A) comparison cases: No evidence in H20.  
- **V2** in **LOW** (B < C) comparison cases: No evidence in H20.  
- **V3** (C/D): No steps in H20.  

**Evidence:**  
- Trajectory H20’s steps confirm V1’s EQUAL → [1,0,0,-1] and V2’s HIGH → [-1,0,0,0].  
- No rules for other comparison cases or valves are supported by this data.  

**Conclusion:**  
The rules for V1 and V2 are fixed based on H20’s steps, but other scenarios remain untested. Future steps must account for unresolved cases.
