---
name: state-prediction-tk06-h16
description: |
  Skill: Valve Rule Inference from Trajectory H16 with Delta Vector Reuse
---

### Skill: Valve Rule Inference from Trajectory H16

**Supported Rules:**
- **Valve V1 (A & B):**
  - **Comparison Case: LOW (A < B)** → Delta vector: `[-1, 0, 0, 0]`  
    *(A decreases by 1, others unchanged)*  
- **Valve V3 (C & D):**
  - **Comparison Case: EQUAL (C = D)** → Delta vector: `[1, 0, 0, 0]`  
    *(A increases by 1, others unchanged)*  

**Observations:**
- Trajectory H16's steps show **V1** and **V3** opening, with **V3** causing unintended A-level changes. This suggests the delta vectors are not strictly tied to assigned tanks, contradicting the initial valve assignment.  
- **Unresolved Cases:**  
  - **V3's other comparison cases (HIGH/LOW)** and **V1's HIGH/EQUAL** are untested.  
  - **Valve V2** is not used in this trajectory, so its rules remain unknown.  

**Evidence:**  
- The delta for V3 and EQUAL comparison increases A by 1, despite V3 being assigned to C and D. This implies either an error in the data or an unaccounted rule affecting all tanks.  
- The delta for V1 and LOW comparison matches the observed A-level decrease, aligning with its assigned tanks.  

**Conclusion:**  
The trajectory establishes rules for V1 (LOW) and V3 (EQUAL), but the observed effects of V3 suggest inconsistencies with the valve assignments. Further testing is required to validate these rules and resolve ambiguities.

[reuse skill: apply-delta-vector-based-on-comparison | when: valve action detected | provides: standardized delta application]
