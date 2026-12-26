

### Skill: Valve Operation Rules for Tank Level Adjustment

**Valve Rules (based on comparison between assigned tanks):**

#### **V1 (A vs B)**
- **HIGH (A > B):**  
  `[A: -1, B: +1, C: 0, D: 0]`  
  *Example:* H05 step 1: A=5→4, B=2→3, C/D unchanged.  
- **LOW (A < B):**  
  `[A: -1, B: 0, C: +1, D: 0]`  
  *Example:* H01 step 5: A=3→2, C=5→6, B/D unchanged.  
- **EQUAL (A = B):**  
  *Unresolved* (no observed instances in trajectories).

#### **V2 (B vs C)**
- **HIGH (B > C):**  
  `[A: 0, B: 0, C: +1, D: 0]`  
  *Example:* H01 step 1: C=3→4, others unchanged.  
- **EQUAL (B = C):**  
  `[A: -1, B: 0, C: +1, D: -1]`  
  *Example:* H02 step 2: A=6→5, D=5→4.  
- **LOW (B < C):**  
  `[A: +1, B: 0, C: +1, D: 0]`  
  *Example:* H03 step 4: A=5→6, C=9→10.

#### **V3 (C vs D)**
- **HIGH (C > D):**  
  `[A: 0, B: -1, C: 0, D: -1]`  
  *Example:* H06 step 1: B=8→7, D=3→2.  
- **EQUAL (C = D):**  
  `[A: 0, B: 0, C: 0, D: +1]`  
  *Example:* H09 step 2: D=9→10.  
- **LOW (C < D):**  
  `[A: 0, B: -1, C: +1, D: +1]`  
  *Example:* H02 step 1: B=4→3, C=2→3, D=4→5.

**Unresolved Cases:**  
- V1's **EQUAL** case has no observed data in the provided trajectories.  

**Validation:**  
All rules align with the given trajectories (e.g., H01, H02, H03, H09). Conflicts are resolved by prioritizing observed patterns over assumptions.