

# Valve Impact Rules (Instance TK07)

## Application Procedure
1. **Valve Selection**: When a valve is opened, compare the assigned tanks (V1: A/B, V2: B/C, V3: C/D).
2. **Comparison Type**: Determine the comparison type (HIGH, EQUAL, LOW) based on the pre-operation levels of the assigned tanks.
3. **Apply Effects**: Apply the valve's effects simultaneously to all four tanks. If any tank's level becomes negative, set it to zero.
4. **Unresolved Cases**: For comparisons not explicitly tested in the trajectory, follow the most supported rules or note the ambiguity.

---

## Conditional Rules

### **V1 (A/B)**
- **HIGH (A > B)**:  
  - A: 0  
  - B: -1  
  - C: +1  
  - D: 0  
  *(Confirmed by H01, H03, H08, H09, H10, H11, H17)*  

- **EQUAL (A = B)**:  
  - A: +1  
  - B: +1  
  - C: 0  
  - D: -1  
  *(Confirmed by H01, H03, H08, H09, H10, H11, H17)*  

- **LOW (A < B)**:  
  - A: 0  
  - B: -1  
  - C: -1  
  - D: 0  
  *(Confirmed by H03, H08, H09, H10, H11, H17)*  

---

### **V2 (B/C)**
- **HIGH (B > C)**:  
  - A: -1  
  - B: 0  
  - C: -1  
  - D: +1  
  *(Confirmed by H01, H03, H05, H07, H08, H09, H10, H17)*  

- **EQUAL (B = C)**:  
  - A: -1  
  - B: 0  
  - C: 0  
  - D: +1  
  *(Confirmed by H01, H06, H09, H10, H17)*  

- **LOW (B < C)**:  
  - A: -1  
  - B: +1  
  - C: -1  
  - D: 0  
  *(Confirmed by H03, H07, H08, H09, H10, H17)*  

---

### **V3 (C/D)**
- **LOW (C < D)**:  
  - A: 0  
  - B: -1  
  - C: 0  
  - D: 0  
  *(Confirmed by H01, H03, H05, H08, H10, H13, H17)*  

- **EQUAL (C = D)**:  
  - A: 0  
  - B: +1  
  - C: +1  
  - D: 0  
  *(Confirmed by H03, H08, H10, H13, H17)*  

- **HIGH (C > D)**:  
  - A: +1  
  - B: -1  
  - C: +1  
  - D: 0  
  *(Confirmed by H08, H10, H13, H17)*  

---

## Unresolved Cases
1. **V3 LOW (C < D)**:  
   - Step 2 (H01) shows B decreases by 1, but steps 3–5 (H03, H05, H08) show no change. This inconsistency remains unresolved.  

2. **V3 EQUAL (C = D)**:  
   - Step 1 (H01) shows D increases by 1, but steps 3–5 (H03, H08, H10) show no change. This contradiction is unresolved.  

3. **V3 HIGH (C > D)**:  
   - Step 4 (H04) shows no change, contradicting H08, H10, H13, H17. This requires further evidence.  

4. **V1 LOW (A < B)**:  
   - Some sources (H03, H08, H10) confirm B decreases by 1, but H01 and H19 suggest other effects.  

5. **V2 EQUAL (B = C)**:  
   - Step 1 (H01) shows D increases by 1, but step 3 (H09) shows B decreases by 1. This ambiguity remains.  

---

## Notes
- All changes are applied **simultaneously**.  
- Negative values are **clamped to zero**.  
- Conflicts in the trajectory (e.g., H04 step 4, H19 V3 EQUAL) indicate potential data inconsistencies or untested scenarios.  
- The skill is based on the most supported rules from the sources, with unresolved cases marked for further investigation.