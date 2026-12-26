

# Valve Action Skill for TK10

## Application Procedure
1. **Identify Valve and Comparison:**  
   - Determine which valve (V1, V2, or V3) is opened and its assigned tank pair (A-B, B-C, or C-D).  
   - Compare the left and right tanks (e.g., A vs B for V1) to determine if the comparison is **HIGH** (left > right), **EQUAL**, or **LOW** (left < right).  

2. **Apply Observed Rules:**  
   - Use the rules below for the tested comparison states.  
   - Clamp any tank level below zero to **0** after applying changes.  

3. **Handle Unresolved Cases:**  
   - If the comparison state is untested for the valve, **do not assume** any effect. This includes cases like V1-Low, V2-High, or V3-High (see unresolved cases below).  

---

## Conditional Rules for Valve Actions

### **V1 (A-B)**
- **HIGH (A > B):**  
  - A: +1  
  - C: -1  
  - D: +1  
  - B: 0  
  *(Observed in H04, H08, H13, H19, H20)*  

- **EQUAL (A = B):**  
  - B: +1  
  - Others: 0  
  *(Observed in H01, H02, H05, H12, H18)*  

- **LOW (A < B):**  
  - B: -1  
  - D: +1  
  - A, C: 0  
  *(Observed in H01, H02, H03, H06, H11, H14, H17, H18)*  

---

### **V2 (B-C)**
- **HIGH (B > C):**  
  - A: +1  
  - B: -1  
  - D: -1  
  - C: 0  
  *(Observed in H01, H04, H06, H13, H15, H16, H18, H20)*  

- **EQUAL (B = C):**  
  - B: -1  
  - D: +1  
  - A, C: 0  
  *(Observed in H02, H08, H12, H15, H18)*  

- **LOW (B < C):**  
  - D: +1  
  - B, C: 0  
  *(Observed in H01, H03, H06, H11, H17, H19)*  

---

### **V3 (C-D)**
- **HIGH (C > D):**  
  - B: +1  
  - C: -1  
  - A, D: 0  
  *(Observed in H06, H14, H19)*  

- **EQUAL (C = D):**  
  - A: +1  
  - B: +1  
  - D: -1  
  - C: 0  
  *(Observed in H01, H02, H14, H18)*  

- **LOW (C < D):**  
  - D: -1  
  - A, B, C: 0  
  *(Observed in H01, H02, H03, H06, H07, H11, H13, H17, H18, H20)*  

---

## Unresolved Cases
The following scenarios are **untested** in the provided trajectories and require further validation:
- **V1 (A-B):**  
  - EQUAL (A = B) behavior in H01, H02, H05, H12, H18.  
  - HIGH (A > B) behavior in H01, H04, H08, H13, H19, H20.  

- **V2 (B-C):**  
  - HIGH (B > C) behavior in H01, H04, H06, H13, H15, H16, H18, H20.  
  - EQUAL (B = C) behavior in H02, H08, H12, H15, H18.  

- **V3 (C-D):**  
  - HIGH (C > D) behavior in H06, H14, H19.  
  - EQUAL (C = D) behavior in H01, H02, H14, H18.  

**Conflicts/Anomalies:**  
- **H07:** D increases in every step despite V3 not being activated.  
- **H17 (Step 4):** V2-HIGH (B > C) resulted in C increasing by 1, contradicting the observed pattern.  
- **H20 (Step 5):** V1-HIGH deviated from the expected pattern (no change to C or D).  

---

## Notes
- **Clamping:** If any tank level becomes negative after applying changes, set it to **0**.  
- **Unresolved Cases:** Avoid assumptions for untested scenarios (e.g., V1-Low, V2-High, V3-High).  
- **Trajectory Limitations:** Rules are derived from specific trajectories and may not generalize universally.  

**Example:**  
If V3 is opened when C = D (e.g., [7, 9, 4, 4] → [8, 10, 4, 3]), apply the EQUAL rule: A and B increase by 1, D decreases by 1. If C < D (e.g., [6, 3, 3, 4] → [6, 3, 3, 3]), apply the LOW rule: D decreases by 1.  

This skill is based on observed patterns and does not rule out alternative behaviors for untested cases.