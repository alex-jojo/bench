---
name: state-prediction-tk02-h13
description: |
  Skill: Valve Rule Inference from Trajectory H13 with Delta Reuse
---

### Skill: Valve Rule Inference from Trajectory H13

**Supported Rules:**
1. **Valve V2 (B and C):**
   - **Comparison EQUAL (B = C):**  
     - Δ = [0, 0, +1, -1]  
     - *Example:* Initial [8,6,6,10] → [8,6,7,9] (C↑1, D↓1).  
   - **Comparison HIGH (B > C):**  
     - Δ = [-1, 0, 0, 0]  
     - *Example:* Initial [7,6,5,9] → [6,6,5,9] (A↓1).  
   - **Comparison LOW (B < C):**  
     - [reuse skill: valve-low-delta-v1-v2-v3 | when: V2 LOW | provides: [-1,+1,0,+1]]  
     - *Example:* Initial [6,5,7,9] → [5,6,6,10] (A↓1, B↑1, D↑1).  

2. **Valve V3 (C and D):**
   - **Comparison LOW (C < D):**  
     - [reuse skill: valve-low-delta-v1-v2-v3 | when: V3 LOW | provides: [-1,0,-1,0]]  
     - *Example:* Initial [8,6,7,9] → [7,6,6,9] (A↓1, C↓1).  
   - **Comparison HIGH (C > D):**  
     - Δ = [0, 0, 0, -1]  
     - *Example:* Initial [8,6,9,7] → [8,6,8,6] (D↓1).  
   - **Comparison EQUAL (C = D):**  
     - Δ = [0, 0, 0, 0]  
     - *Example:* Initial [8,6,7,7] → [8,6,7,7] (No change).  

3. **Valve V1 (A and B):**
   - **Comparison HIGH (A > B):**  
     - Δ = [-1, 0, -1, +1]  
     - *Example:* Initial [7,6,6,9] → [6,6,5,10] (A↓1, C↓1, D↑1).  
   - **Comparison EQUAL (A = B):**  
     - Δ = [+1, 0, 0, -1]  
     - *Example:* Initial [6,6,5,10] → [7,6,5,9] (A↑1, D↓1).  
   - **Comparison LOW (A < B):**  
     - [reuse skill: valve-low-delta-v1-v2-v3 | when: V1 LOW | provides: [+1,0,0,0]]  
     - *Example:* Initial [5,6,5,9] → [6,6,5,9] (A↑1).  

**Observations:**
- **Confirmed:** Rules for V2 (EQUAL, HIGH), V3 (LOW, HIGH, EQUAL), and V1 (HIGH, EQUAL) align with the trajectory.  
- **Resolved via reuse:** LOW cases for V1, V2, V3 now delegate to canonical delta vectors.  
- **Anomalies:** Changes to non-connected tanks (e.g., D during V2 opens) suggest potential unmodeled interactions or trajectory errors.  

**Caveats:**  
- This skill applies only to the observed cases in trajectory H13.  
- Reused deltas assume valid LOW conditions for V1, V2, V3.  
- Unresolved cases for V2 LOW, V3 HIGH/EQUAL, and V1 LOW are now handled via the shared skill.
