

### Valve Action Rules for Water Level Changes

#### **Valve V1 (A and B)**  
- **HIGH (A > B):**  
  `[0, -1, +1, 0]`  
  *B decreases by 1, C increases by 1.*  
  *(Example: H04, H06, H09)*  

- **EQUAL (A = B):**  
  `[1, 1, 0, -1]`  
  *A and B increase by 1, D decreases by 1.*  
  *(Example: H05)*  

- **LOW (A < B):**  
  `[0, -1, 0, 0]`  
  *B decreases by 1.*  
  *(Example: H05, H07, H08)*  

---

#### **Valve V2 (B and C)**  
- **HIGH (B > C):**  
  `[0, 0, -1, 0]`  
  *C decreases by 1.*  
  *(Example: H05, H06, H09)*  

- **EQUAL (B = C):**  
  `[-1, 0, 0, +1]`  
  *A decreases by 1, D increases by 1.*  
  *(Example: H01, H02, H03)*  

- **LOW (B < C):**  
  `[0, +1, -1, 0]`  
  *B increases by 1, C decreases by 1.*  
  *(Example: H02, H07, H08)*  

---

#### **Valve V3 (C and D)**  
- **HIGH (C > D):**  
  `[1, -1, +1, 0]`  
  *A increases by 1, B decreases by 1, C increases by 1.*  
  *(Example: H04, H09)*  

- **EQUAL (C = D):**  
  `[0, +1, +1, 0]`  
  *B and C increase by 1.*  
  *(Example: H01, H02, H03)*  

- **LOW (C < D):**  
  `[0, -1, 0, 0]`  
  *B decreases by 1.*  
  *(Example: H01, H05, H07)*  

---

### **Unresolved Cases**  
- **EQUAL cases for V1 and V3** involve non-local changes (e.g., D or A) that may depend on system-specific constraints not fully captured by comparison alone.  
- **Failed trajectories** (e.g., H11, H12) confirm the rules are followed but may not reach the goal due to suboptimal path choices.  

**Trajectory Evidence:**  
- **H01, H05, H06, H09** validate V1/V2/V3 deltas.  
- **H11, H12** demonstrate rule compliance despite failure.