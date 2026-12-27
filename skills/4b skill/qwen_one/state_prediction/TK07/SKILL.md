

**Skill: Valve Rules and Comparison Cases**  
Based on the provided trajectories, the following rules govern the water level changes for each valve and comparison case:  

### **Valve V1 (A-B):**  
- **HIGH (A > B):**  
  - Delta: `[0, -1, +1, 0]`  
  - Example: H01 (A=8, B=7 → HIGH → A stays, B-1, C+1, D same).  
- **EQUAL (A = B):**  
  - Delta: `[1, 1, 0, -1]`  
  - Example: H05 (A=2, B=2 → EQUAL → A+1, B+1, C same, D-1).  
- **LOW (A < B):**  
  - Delta: `[0, +1, -1, 0]`  
  - Example: H04 (A=8, B=6 → LOW → B+1, C-1, others same).  

### **Valve V2 (B-C):**  
- **HIGH (B > C):**  
  - Delta: `[0, 0, -1, 0]`  
  - Example: H02 (B=9, C=4 → HIGH → C-1, others same).  
- **EQUAL (B = C):**  
  - Delta: `[-1, 0, 0, +1]`  
  - Example: H01 (B=8, C=8 → EQUAL → A-1, D+1).  
- **LOW (B < C):**  
  - Delta: `[-1, +1, -1, 0]`  
  - Example: H07 (B=3, C=6 → LOW → A-1, B+1, C-1).  

### **Valve V3 (C-D):**  
- **EQUAL (C = D):**  
  - Delta: `[0, +1, +1, 0]`  
  - Example: H02 (C=3, D=3 → EQUAL → B+1, C+1).  
- **LOW (C < D):**  
  - Delta: `[0, -1, 0, 0]`  
  - Example: H01 (C=8, D=10 → LOW → B-1).  
- **HIGH (C > D):**  
  - Delta: `[0, 0, 0, 0]` (only observed in H04 where C=9, D=3 → no change).  

### **Unresolved Cases:**  
- **V3 in HIGH case:** Only one instance (H04) shows no change. No other cases with C > D were found, so this rule is tentative.  
- **V1 in LOW case:** Confirmed with H04, but no other explicit examples for verification.  

### **Key Observations:**  
- The deltas are consistent across most cases for V1, V2, and V3 in EQUAL/LOW cases.  
- V3's HIGH case rule is derived from a single trajectory (H04) and may require further validation.  
- All changes apply simultaneously to all four tanks, regardless of valve assignment.  

This skill can be applied to predict outcomes for new states by determining the valve, comparison case, and applying the corresponding delta vector.