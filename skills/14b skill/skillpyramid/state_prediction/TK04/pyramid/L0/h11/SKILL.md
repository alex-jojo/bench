---
name: state-prediction-tk04-h11
description: |
  Skill: Valve Action Effects from Trajectory H11
---

### Skill: Valve Action Effects from Trajectory H11

**Observed Rules:**
1. **V2 (B-C) in HIGH (B > C):**  
   - **Delta:** `[+1, -1, +1, 0]`  
   - **Effect:** A↑1, B↓1, C↑1, D unchanged.  
   - **Evidence:** Step 1: `[4,3,2,3]` → `[5,2,3,3]`.  

2. **V2 (B-C) in LOW (B < C):**  
   - **Delta:** `[0, 0, 0, +1]`  
   - **Effect:** D↑1, others unchanged.  
   - **Evidence:** Step 4: `[7,2,3,3]` → `[7,2,3,4]`.  

3. **V1 (A-B) in HIGH (A > B):**  
   - **Delta:** `[+1, 0, -1, +1]`  
   - **Effect:** A↑1, C↓1, D↑1, B unchanged.  
   - **Evidence:** Step 2: `[5,2,3,3]` → `[6,2,2,4]`.  

4. **V3 (C-D) in LOW (C < D):**  
   - **Delta:** `[+1, 0, +1, -1]`  
   - **Effect:** A↑1, C↑1, D↓1, B unchanged.  
   - **Evidence:** Step 3: `[6,2,2,4]` → `[7,2,3,3]`.  

**Unresolved Cases:**  
- **EQUAL comparisons** for any valve (e.g., V1 when A=B, V2 when B=C, V3 when C=D) are **untested** in this trajectory.  
- **Other valve-comparison combinations** (e.g., V1 in LOW, V3 in HIGH) are **not observed** here.  

**Conclusion:**  
The trajectory confirms specific valve-comparison rules but does not rule out alternative effects for untested cases. Apply observed deltas only when the comparison case matches.
