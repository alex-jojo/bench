

# Valve Effects Based on Tank Comparisons (TK04)

## Application Procedure
1. **Compare tanks** for the valve's connected pair (e.g., V1 compares A and B).
2. **Determine the comparison state** (HIGH, EQUAL, LOW) based on current levels.
3. **Apply the corresponding rule** for the valve and comparison state.
4. **Update all tanks simultaneously**, ensuring no level drops below zero.
5. **Repeat** for each valve action in sequence.

---

## Conditional Rules

### **Valve V1 (A and B)**
- **HIGH (A > B):**  
  - **A increases by 1**, **B remains unchanged**.  
  - *Supported by H01, H07, H08, H09, H11, H16, H18.*  
- **LOW (A < B):**  
  - **B increases by 1**, **A remains unchanged**.  
  - *Supported by H01, H02, H04, H05, H07, H08, H09, H11, H12, H14, H16, H18.*  
- **EQUAL (A == B):**  
  - **No change**.  
  - *Supported by H01, H02, H03, H07, H08, H10, H12, H14, H18.*  
  - *Conflicts with H05 (A decreases), H06 (A and B both change), H15 (A increases and B decreases).*  

---

### **Valve V2 (B and C)**
- **HIGH (B > C):**  
  - **B decreases by 1**, **C increases by 1**.  
  - *Supported by H01, H02, H04, H07, H08, H11, H15, H17.*  
- **LOW (B < C):**  
  - **B increases by 1**, **C decreases by 1**.  
  - *Supported by H01, H02, H04, H07, H08, H11, H15, H17.*  
- **EQUAL (B == C):**  
  - **Both B and C increase by 1**.  
  - *Supported by H01, H02, H04, H07, H08, H11, H15, H17.*  
  - *Conflicts with H03 (no change), H05 (no change), H06 (no change).*  

---

### **Valve V3 (C and D)**
- **HIGH (C > D):**  
  - **C decreases by 1**, **D increases by 1**.  
  - *Supported by H01, H03, H04, H05, H07, H08, H11, H15, H18, H19, H20.*  
- **LOW (C < D):**  
  - **C increases by 1**, **D decreases by 1**.  
  - *Supported by H01, H04, H07, H08, H11, H15, H18, H19, H20.*  
- **EQUAL (C == D):**  
  - **D increases by 1** (no change to C).  
  - *Supported by H01, H04, H05, H07, H08, H09, H11, H15, H19, H20.*  
  - *Conflicts with H03 (no change), H06 (no change), H08 (no change), H17 (no change).*  

---

## Unresolved Cases

### **V1**
- **EQUAL (A == B):**  
  - Conflicts between *no change* (H01, H07, H08, H09, H10, H12, H14, H18) and *A decreases* (H05), *A and B both change* (H06), or *A increases and B decreases* (H03, H06, H15).  
- **HIGH (A > B):**  
  - Conflicts between *A increases* (H01, H07, H08, H09, H11, H16, H18) and *A decreases* (H05, H19, H20) or *A increases and B decreases* (H03, H06, H15).  

### **V2**
- **LOW (B < C):**  
  - Conflicts between *B increases and C decreases* (H01, H02, H04, H07, H08, H11, H15, H17) and *no change* (H03, H05, H06).  
- **EQUAL (B == C):**  
  - Conflicts between *both increase* (H01, H02, H04, H07, H08, H11, H15, H17) and *no change* (H03, H05, H06).  

### **V3**
- **EQUAL (C == D):**  
  - Conflicts between *D increases* (H01, H04, H05, H07, H08, H09, H11, H15, H19, H20) and *no change* (H03, H06, H08, H17).  

---

## Notes
- **Simultaneous Changes:** All adjustments occur at once. If a tank's level drops below zero, it is set to zero.  
- **Unresolved Cases:** Rules for **V1 EQUAL**, **V1 HIGH**, **V2 EQUAL**, **V2 LOW**, **V3 EQUAL** lack consensus.  
- **Special Cases:** Some sources suggest indirect effects (e.g., V2 affecting D), but this conflicts with valve assignments.  

This skill combines observed patterns from multiple trajectories but acknowledges unresolved conflicts. Future validation is needed for untested scenarios.