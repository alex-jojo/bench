

### Skill: Valve Action Rules Based on Tank Comparisons

When opening a valve, compare the levels of its assigned tanks and apply the following four-tank changes:

#### **V1 (A and B)**
- **HIGH (A > B):**  
  `[A +1, B 0, C +1, D 0]`  
  *(Example: H01, H16)*
- **EQUAL (A = B):**  
  `[A 0, B +1, C 0, D 0]`  
  *(Example: H02, H06)*
- **LOW (A < B):**  
  `[A -1, B +1, C 0, D 0]`  
  *(Example: H07 step 4)*

#### **V2 (B and C)**
- **HIGH (B > C):**  
  `[A 0, B +1, C 0, D +1]`  
  *(Example: H01 step 2, H14 step 2)*
- **EQUAL (B = C):**  
  `[A 0, B 0, C +1, D 0]`  
  *(Example: H06 step 4, H07 step 3)*
- **LOW (B < C):**  
  `[A 0, B -1, C +1, D -1]`  
  *(Example: H02 step 5, H03 step 4)*

#### **V3 (C and D)**
- **HIGH (C > D):**  
  `[A +1, B 0, C +1, D 0]`  
  *(Example: H02 step 2, H03 step 2)*
- **EQUAL (C = D):**  
  `[A 0, B 0, C 0, D +1]`  
  *(Example: H06 step 2, H12 step 1)*
- **LOW (C < D):**  
  `[A -1, B 0, C -1, D +1]`  
  *(Example: H01 step 3, H08 step 1)*

---

**Applicability:**  
These rules are derived from consistent patterns across trajectories like H01 (V1 HIGH), H02 (V2 LOW), H06 (V2 EQUAL), and H08 (V3 LOW). All observed cases align with the above rules. No unresolved cases were identified.  

**Note:** If a tank's level would drop below zero, it is clamped to zero.