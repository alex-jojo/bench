---
name: state-prediction-tk02-h09
description: |
  Skill: Valve Delta Rules for Tank Level Changes with Reused Delta Vectors
---

### Skill: Valve Delta Rules for Tank Level Changes with Reused Delta Vectors

#### **Supported Rules**
1. **Valve V1**:
   - **EQUAL (A = B)**:  
     Delta vector: `[+1, 0, 0, -1]`  
     *Example*: Initial `[4,4,5,3]` → `[5,4,5,2]` (A↑1, D↓1).
   - **HIGH (A > B)**:  
     Delta vector: `[-1, 0, -1, +1]`  
     *Example*: Initial `[5,4,6,2]` → `[4,4,5,3]` (A↓1, C↓1, D↑1).
   - **LOW (A < B)**:  
     [reuse skill: valve-low-delta-v1-v2-v3 | when: V1 LOW | provides: delta vector]

2. **Valve V2**:
   - **LOW (B < C)**:  
     [reuse skill: valve-low-delta-v1-v2-v3 | when: V2 LOW | provides: delta vector]
   - **EQUAL (B = C)**:  
     Delta vector: `[0, 0, 0, 0]`  
     *Example*: Initial `[2,6,6,5]` → `[2,6,6,5]` (no change).

3. **Valve V3**:
   - **HIGH (C > D)**:  
     Delta vector: `[0, 0, +1, 0]`  
     *Example*: Initial `[5,4,5,2]` → `[5,4,6,2]` (C↑1).
   - **LOW (C < D)**:  
     [reuse skill: valve-low-delta-v1-v2-v3 | when: V3 LOW | provides: delta vector]

#### **Unresolved Cases**
- **Valve V2 HIGH (B > C)**: No observed examples.  
- **Valve V3 EQUAL (C = D)** and **LOW (C < D)**: No observed examples.  
- **Valve V1 HIGH** and **LOW** cases may have inconsistent behavior (e.g., step 8 shows no change for V3 HIGH, conflicting with step 2).

#### **Observations**
- The rules are consistent for observed cases but cannot generalize to untested scenarios.  
- Step 8 (V3 HIGH) shows no change, contradicting step 2's delta vector, suggesting potential data inconsistencies or unaccounted constraints (e.g., clamping or hidden rules).  
- All changes are applied simultaneously to all four tanks, even if the valve affects only two.  

#### **Caveats**
- Unresolved cases (e.g., V2 HIGH) require further evidence.  
- The delta vector for V3 HIGH may vary under specific conditions (e.g., clamping to zero).
