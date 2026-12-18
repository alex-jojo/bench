---
name: state-prediction-tk06-h10
description: |
  Skill: Valve Rule Inference for Tank Level Changes with Delta Vector Reuse
---

### Skill: Valve Rule Inference for Tank Level Changes with Delta Vector Reuse

**Supported Rules:**
- **Valve V1** (A-B):
  - **Comparison Case LOW (A < B):**  
    - Trigger: [reuse skill: apply-delta-vector-based-on-comparison | when: V1 LOW | provides: [-1, 0, 0, 0]]
  - **Comparison Case EQUAL (A = B):**  
    - Trigger: [reuse skill: apply-delta-vector-based-on-comparison | when: V1 EQUAL | provides: [0, -1, -1, 0]]
- **Valve V3** (C-D):  
  - **Comparison Case EQUAL (C = D):**  
    - Trigger: [reuse skill: apply-delta-vector-based-on-comparison | when: V3 EQUAL | provides: [0, 0, +1, 0]]

**Unresolved Cases:**
- **Valve V3** (C-D):  
  - **Comparison Case LOW (C < D):**  
    - No direct evidence from the trajectory.  
    - Possible delta: C decreases by 1, D remains unchanged.  
  - **Comparison Case HIGH (C > D):**  
    - No direct evidence from the trajectory.  
    - Possible delta: D increases by 1, C remains unchanged.  

**Observations from Trajectory H10:**
- **Step 1 (V1, LOW):**  
  - Before: `[6,7,6,6]` → After: `[5,7,6,6]` (A-1, B same).  
- **Step 4 (V1, EQUAL):**  
  - Before: `[7,7,6,6]` → After: `[7,6,5,6]` (B-1, C-1).  
- **Step 3 (V3, EQUAL):**  
  - Before: `[6,7,6,6]` → After: `[7,7,6,6]` (A+1, B same).  
  - **Note:** This contradicts the expected effect of V3 on C/D, suggesting potential data inconsistency or untested rules.  

**Untested Possibilities:**
- The effect of V3 on A/B in Step 3 may indicate an unaccounted interaction or a rule not captured in the provided steps.  
- The delta for V1 in EQUAL case affecting C (Step 4) may imply an indirect dependency not tied to the valve's direct connections.  

**Conclusion:**  
The rules for V1 and V3 are partially inferred from the trajectory, but inconsistencies in Step 3 and Step 4 suggest unresolved cases. Future tasks should validate these rules with additional data.
