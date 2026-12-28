---
name: state-prediction-tk11-h11
description: |
  **Skill Output:**
---

**Skill Output:**  
Based on the trajectory H11, the following rules are supported:  

1. **Valve V1**:  
   - **EQUAL (A == B)**: Delta = `[-1, +1, 0, 0]` (A decreases by 1, B increases by 1).  
   - **LOW (A < B)**: Delta = `[+1, -1, 0, 0]` (A increases by 1, B decreases by 1).  
   *Unresolved*: No evidence for HIGH (A > B) comparisons.  

2. **Valve V2**:  
   - **LOW (B < C)**: Delta = `[0, -1, 0, 0]` (B decreases by 1, C remains unchanged).  
   *Unresolved*: No evidence for HIGH (B > C) or EQUAL (B == C) comparisons.  

3. **Valve V3**:  
   - **HIGH (C > D)**: Delta = `[0, 0, -1, 0]` (C decreases by 1, D remains unchanged).  
   *Unresolved*: No evidence for EQUAL (C == D) or LOW (C < D) comparisons.  

**Unverified Possibilities**:  
- For V1, HIGH (A > B) comparisons may have different deltas (not tested in this trajectory).  
- For V2 and V3, other comparison cases (EQUAL, LOW, or HIGH) may have unobserved deltas.  

**Evidence**:  
- Step 1 (V1, EQUAL): [5,5,9,2] → [4,6,9,2].  
- Step 2 (V3, HIGH): [4,6,9,2] → [4,5,8,2].  
- Step 3 (V1, LOW): [4,5,8,2] → [5,4,8,3].  
- Step 4 (V2, LOW): [5,4,8,3] → [5,3,8,4].  

**Note**: A single example cannot confirm or deny rules for untested comparison cases.
