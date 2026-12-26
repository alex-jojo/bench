

### Skill: Valve Action Rules for Water Level Adjustments

**Rules for Valve Actions**  
Each valve (V1, V2, V3) modifies water levels in all four tanks based on the comparison between its assigned tanks (V1: A vs B, V2: B vs C, V3: C vs D). The changes are determined by the comparison result (HIGH, EQUAL, LOW) and are applied as a fixed delta vector to all four tanks.  

---

#### **Valve V1 (A-B)**  
- **HIGH (A > B)**: `[+1, 0, -1, +1]`  
  - Example: H01 Step 4, H08 Step 2  
- **EQUAL (A = B)**: `[0, +1, 0, 0]`  
  - Example: H02 Step 1  
- **LOW (A < B)**: `[0, -1, 0, +1]`  
  - Example: H06 Step 1 (conflict noted in H07 Step 5)  

---

#### **Valve V2 (B-C)**  
- **HIGH (B > C)**: `[+1, -1, 0, -1]`  
  - Example: H01 Step 5  
- **EQUAL (B = C)**: `[0, -1, 0, +1]`  
  - Example: H01 Step 5, H08 Step 2  
- **LOW (B < C)**: `[0, 0, 0, +1]`  
  - Example: H03 Step 4  

---

#### **Valve V3 (C-D)**  
- **HIGH (C > D)**: `[0, +1, -1, 0]`  
  - Example: H06 Step 4, H19 Step 1  
- **EQUAL (C = D)**: `[+1, +1, 0, -1]`  
  - Example: H01 Step 1, H10 Step 1  
- **LOW (C < D)**: `[0, 0, 0, -1]`  
  - Example: H09 Step 1, H02 Step 4  

---

**Unresolved Cases**  
- **V1 LOW**: Inconsistent delta observed in H07 Step 5 (`[0, +1, 0, +1]`) vs expected `[0, -1, 0, +1]`.  
- **V1 HIGH**: Confirmed in H01 Step 4 and H08 Step 2.  

**Citations**  
- Conflicts: H06 Step 1 (V1 LOW), H07 Step 5 (V1 LOW).  
- Consistent examples: H01, H02, H03, H06, H08, H09, H19.  

**Applicability**  
Apply the delta vector for the valve and comparison case (HIGH/EQUAL/LOW) to all four tanks simultaneously, clamping negative values to 0.