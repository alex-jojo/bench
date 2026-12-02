

# Valve Effect Skill for Tank Level Predictions

## Application Procedure
1. **Determine Comparison:** For the specified valve, compare the levels of its connected tanks (A-B for V1, B-C for V2, C-D for V3). Use "HIGH" (left > right), "EQUAL" (left == right), or "LOW" (left < right).
2. **Apply Valve Rule:** Based on the comparison, apply the corresponding rule for the valve (see Conditional Rules below). All changes occur simultaneously.
3. **Clamp Values:** If any tank level drops below zero after adjustment, set it to zero.
4. **Output Result:** Provide the updated levels for all four tanks (A, B, C, D).

---

## Conditional Rules

### **Valve V1 (A and B)**
- **LOW (A < B):**  
  - **A decreases by 1**, **B remains unchanged**.  
  - *Example:* [3, 4, 7, 7] → [2, 4, 7, 7] (A=3 < B=4).  
- **HIGH (A > B):**  
  - **B increases by 1**, **A remains unchanged**.  
  - *Example:* [11, 5, 7, 7] → [11, 6, 7, 7] (A=11 > B=5).  
- **EQUAL (A == B):**  
  - **No change** (confirmed in H09, H18, H19).  
  - *Example:* [4, 4, 6, 6] → [4, 4, 6, 6].  

### **Valve V2 (B and C)**
- **LOW (B < C):**  
  - **B increases by 1**, **C remains unchanged**.  
  - *Example:* [2, 4, 7, 7] → [3, 4, 7, 7] (B=4 < C=7).  
- **HIGH (B > C):**  
  - **C increases by 1**, **B remains unchanged**.  
  - *Example:* [5, 11, 7, 9] → [5, 11, 8, 9] (B=11 > C=7).  
- **EQUAL (B == C):**  
  - **No change** (confirmed in H09, H18, H19).  
  - *Example:* [5, 4, 4, 9] → [5, 4, 4, 9].  

### **Valve V3 (C and D)**
- **LOW (C < D):**  
  - **D decreases by 1**, **C remains unchanged**.  
  - *Example:* [5, 10, 7, 10] → [5, 10, 7, 9] (C=7 < D=10).  
- **HIGH (C > D):**  
  - **C decreases by 1**, **D increases by 1**.  
  - *Example:* [5, 10, 8, 7] → [5, 10, 7, 8] (C=8 > D=7).  
- **EQUAL (C == D):**  
  - **No change** (confirmed in H01, H02, H04, H06, H07, H08, H09, H10, H13, H14, H15, H16, H18, H19, H20).  
  - *Example:* [5, 10, 7, 7] → [5, 10, 7, 7].  

---

## Unresolved Cases

### **Valve V1**
- **EQUAL (A == B):**  
  - *Conflict:* H02 and H05 suggest B or C may decrease, but H09, H18, H19 confirm no change.  
  - *Evidence:* Trajectory H09 and H18 validate "no change" for EQUAL.  
- **LOW (A < B):**  
  - *Consistency:* H01, H09, H18, H19 confirm A decreases.  
- **HIGH (A > B):**  
  - *Consistency:* H01, H09, H18, H19 confirm B increases.  

### **Valve V2**
- **EQUAL (B == C):**  
  - *Conflict:* H05 and H10 suggest indirect changes (A or D), but H09, H18, H19 confirm no change.  
  - *Evidence:* Trajectory H09 and H18 validate "no change" for EQUAL.  
- **LOW (B < C):**  
  - *Consistency:* H02, H03, H04, H07, H08, H10, H13, H14, H15, H16, H18, H19 confirm B increases.  
- **HIGH (B > C):**  
  - *Consistency:* H01, H04, H06, H07, H08, H10, H13, H14, H15, H16, H18, H19 confirm C increases.  

### **Valve V3**
- **EQUAL (C == D):**  
  - *Conflict:* H03 and H10 suggest A increases, but H01, H02, H04, H06, H07, H08, H09, H13, H14, H15, H16, H18, H19, H20 confirm no change.  
  - *Evidence:* Trajectory H01 and H02 validate "no change" for EQUAL.  
- **LOW (C < D):**  
  - *Consistency:* H01, H02, H03, H04, H06, H07, H08, H09, H10, H13, H14, H15, H16, H18, H19, H20 confirm D decreases.  
- **HIGH (C > D):**  
  - *Consistency:* H01, H02, H03, H04, H06, H07, H08, H09, H10, H13, H14, H15, H16, H18, H19, H20 confirm C decreases and D increases.  

---

## Notes
- **Simultaneous Changes:** All adjustments for a valve occur at once.  
- **Clamping:** Tank levels cannot drop below zero.  
- **Unresolved Cases:** Rules for EQUAL comparisons in V1, V2, and V3 are confirmed by majority of sources. Exceptions (e.g., H03, H10) are noted but not generalized.  
- **Data Inconsistencies:** Anomalies in trajectories (e.g., H02, H05, H10) suggest potential errors or untested rules, but the skill prioritizes consistent patterns.  

This skill provides deterministic rules for valve effects based on observed patterns, with clear documentation of unresolved cases.