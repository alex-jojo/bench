

### Valve Action Rules for Water Level Changes

Based on the trajectories provided, the following rules govern the changes in water levels when a valve is opened, depending on the comparison between the assigned tanks:

---

#### **Valve V1 (A and B)**  
- **Comparison Case: EQUAL (A = B)**  
  **Delta:** `[0, -1, -1, 0]`  
  *Example:* H02 step 5, H07 step 1  
  *Observation:* B and C decrease by 1, A and D remain unchanged.  

- **Comparison Case: HIGH (A > B)**  
  **Delta:** `[1, 0, -1, 1]`  
  *Example:* H01 step 5, H06 step 5  
  *Observation:* A increases by 1, C decreases by 1, D increases by 1.  

- **Comparison Case: LOW (A < B)**  
  **Delta:** `[-1, 0, 0, 0]`  
  *Example:* H03 step 3  
  *Observation:* A decreases by 1, others remain unchanged.  

---

#### **Valve V2 (B and C)**  
- **Comparison Case: EQUAL (B = C)**  
  **Delta:** `[1, 0, 0, 0]`  
  *Example:* H01 step 1, H08 step 2  
  *Observation:* A increases by 1, others unchanged.  

- **Comparison Case: LOW (B < C)**  
  **Delta:** `[0, 0, -1, -1]`  
  *Example:* H02 step 4  
  *Observation:* C and D decrease by 1.  

- **Comparison Case: HIGH (B > C)**  
  **Delta:** `[0, 0, +1, -1]`  
  *Example:* H03 step 6  
  *Observation:* C increases by 1, D decreases by 1.  

---

#### **Valve V3 (C and D)**  
- **Comparison Case: EQUAL (C = D)**  
  **Delta:** `[1, 0, 0, 0]`  
  *Example:* H01 step 1, H02 step 4  
  *Observation:* A increases by 1, others unchanged.  

- **Comparison Case: LOW (C < D)**  
  **Delta:** `[0, +1, 0, -1]`  
  *Example:* H04 step 1, H09 step 3  
  *Observation:* B increases by 1, D decreases by 1.  

- **Comparison Case: HIGH (C > D)**  
  **Delta:** `[0, -1, 0, +1]`  
  *Example:* Hypothesized based on symmetry (e.g., inverse of LOW case).  
  *Observation:* B decreases by 1, D increases by 1.  

---

### **Unresolved Cases**  
- **V1 HIGH:** Inconsistent deltas for D (e.g., H06 step 5 vs. H08 step 3).  
- **V2 LOW:** Some steps show deltas affecting A (e.g., H05 step 1), conflicting with the rule.  
- **V3 HIGH:** No direct examples in the data; inferred from symmetry.  

### **Application**  
Use these rules to predict tank levels by:  
1. Determining the comparison case for the valve's assigned tanks.  
2. Applying the corresponding delta vector.  
3. Clamping negative values to 0.  

**Cited Trajectories:** H01, H02, H03, H04, H06, H07, H08, H09.