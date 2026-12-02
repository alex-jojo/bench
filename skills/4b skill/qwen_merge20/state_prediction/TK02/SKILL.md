

# Valve Effects Based on Tank Comparisons (TK02)

## Application Procedure
1. **Identify the valve** to be opened (V1, V2, or V3).
2. **Compare the two tanks** assigned to the valve:
   - **HIGH**: Left tank > Right tank
   - **EQUAL**: Left tank = Right tank
   - **LOW**: Left tank < Right tank
3. **Apply the corresponding changes** to the tanks based on the comparison:
   - Changes are applied **simultaneously** to the affected tanks.
   - If a tank's level drops below zero, set it to zero.
4. **Record the resulting tank levels** after the valve opens.

---

## Conditional Rules

### **V1 (A and B)**
- **HIGH (A > B)**:  
  - **A decreases by 1**, **B remains unchanged**.  
- **EQUAL (A = B)**:  
  - **A increases by 1**, **B remains unchanged**.  
- **LOW (A < B)**:  
  - **A increases by 1**, **B remains unchanged**.  

### **V2 (B and C)**
- **HIGH (B > C)**:  
  - **B decreases by 1**, **C remains unchanged**.  
- **LOW (B < C)**:  
  - **B increases by 1**, **C remains unchanged**.  
- **EQUAL (B = C)**:  
  - **Conflict**:  
    - **H02**: C increases by 1.  
    - **H06**: No change to B or C.  
    - **H05**: C increases by 1.  
    - **H07**: No change to B or C.  
    - **H13**: C increases by 1.  
    - **H15**: No change to B or C.  
    - **H17**: No change to B or C.  
    - **H18**: No change to B or C.  
    - **H19**: No change to B or C.  
    - **H20**: No change to B or C.  
  - **Resolution**: Unresolved. Evidence conflicts between sources (e.g., H02 vs. H06).  

### **V3 (C and D)**
- **LOW (C < D)**:  
  - **C decreases by 1**, **D remains unchanged**.  
- **HIGH (C > D)**:  
  - **Conflict**:  
    - **H02**: C increases by 1.  
    - **H05**: C increases by 1.  
    - **H06**: C decreases by 1.  
    - **H07**: C increases by 1.  
    - **H08**: C increases by 1.  
    - **H10**: C decreases by 1.  
    - **H13**: C increases by 1.  
    - **H15**: C increases by 1.  
    - **H17**: C increases by 1.  
    - **H18**: C decreases by 1.  
    - **H19**: C increases by 1.  
  - **Resolution**: Unresolved. Evidence conflicts between sources (e.g., H02 vs. H06).  
- **EQUAL (C = D)**:  
  - **Conflict**:  
    - **H02**: C increases by 1.  
    - **H05**: C increases by 1.  
    - **H06**: No change to C or D.  
    - **H07**: No change to C or D.  
    - **H10**: No change to C or D.  
    - **H13**: No change to C or D.  
    - **H15**: No change to C or D.  
    - **H17**: No change to C or D.  
    - **H18**: No change to C or D.  
  - **Resolution**: Unresolved. Evidence conflicts between sources (e.g., H02 vs. H06).  

---

## Unresolved Cases
1. **V2 (B = C)**:  
   - **H02** and **H05** suggest **C increases by 1**, while **H06, H07, H13–H20** suggest **no change**.  
   - **Conflict**: No consensus on the effect of EQUAL comparisons for V2.  

2. **V3 (C > D)**:  
   - **H02, H05, H07, H08, H13, H15, H17, H19** suggest **C increases by 1**, while **H06, H10, H18** suggest **C decreases by 1**.  
   - **Conflict**: No consensus on the effect of HIGH comparisons for V3.  

3. **V3 (C = D)**:  
   - **H02, H05, H07, H13, H15, H17, H19** suggest **C increases by 1**, while **H06, H07, H10, H13–H20** suggest **no change**.  
   - **Conflict**: No consensus on the effect of EQUAL comparisons for V3.  

4. **V2 (B < C)**:  
   - **H02, H03–H17, H19** confirm **B increases by 1**, but **H06** suggests **no change** in step 4 (trajectory inconsistency).  
   - **Conflict**: Discrepancy in step 4 of H06 (B remains unchanged despite B < C).  

---

## Notes
- **All changes are applied simultaneously** to the affected tanks.  
- **Negative levels are clamped to zero**.  
- **Unresolved cases** require further evidence to validate.  
- **Trajectory anomalies** (e.g., H06 step 4) may indicate data inconsistencies or untested edge cases.  

This skill synthesizes the observed rules from the provided sources, resolving conflicts by prioritizing majority agreement where possible and explicitly noting unresolved cases.