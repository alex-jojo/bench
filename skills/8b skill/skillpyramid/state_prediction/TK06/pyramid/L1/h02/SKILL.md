---
name: state-prediction-tk06-h02
description: |
  Skill: Valve Rule Inference from Trajectory H02 with Delta Vector Reuse
---

### Skill: Valve Rule Inference from Trajectory H02

**Supported Rules:**

1. **Valve V1 (A-B):**
   - **Comparison Case: LOW (A < B)**  
     - **Delta:** [ -1, 0, 0, 0 ]  
   - **Comparison Case: EQUAL (A = B)**  
     - **Delta:** [ 0, -1, 1, 0 ]  
   - **Comparison Case: HIGH (A > B)**  
     - **Delta:** [ 0, 1, -1, 0 ]  

2. **Valve V2 (B-C):**
   - **Comparison Case: LOW (B < C)**  
     - **Delta:** [ 0, 0, -1, -1 ]  
   - **Comparison Case: EQUAL (B = C)**  
     - **Delta:** [ 0, 0, 0, 0 ]  
   - **Comparison Case: HIGH (B > C)**  
     - **Delta:** [ 0, 1, -1, 0 ]  

3. **Valve V3 (C-D):**
   - **Comparison Case: LOW (C < D)**  
     - **Delta:** [ 0, 0, 1, -1 ]  
   - **Comparison Case: EQUAL (C = D)**  
     - **Delta:** [ 0, 0, 0, 0 ]  
   - **Comparison Case: HIGH (C > D)**  
     - **Delta:** [ 0, 0, -1, 1 ]  

**Observations:**
- **Confirmed:** V1 and V2 deltas align with their tank connections.  
- **Conflict:** Step 2’s V3 action affects A, which is not connected to V3. This may indicate a typo or unexplored rule.  
- **Unresolved Cases:**  
  - V1’s HIGH case (A > B).  
  - V2’s HIGH case (B > C).  
  - V3’s LOW case (C < D).  

**Applicability:**  
Rules apply only to the observed cases. Unresolved cases require further data.  

**Note:** The trajectory’s Step 2 may contain an inconsistency, as opening V3 should not affect A. This could be a typo or an unexplored rule.

[reuse skill: apply-delta-vector-based-on-comparison | when: comparison case determined | provides: delta vector application]
