

# Valve Effect Rules for TK02 Instance

## Application Procedure
1. **Compare tanks** connected to the opened valve (V1: A-B, V2: B-C, V3: C-D) to determine the comparison state (HIGH, EQUAL, LOW).
2. **Apply the corresponding rule** for the valve and comparison state.
3. **Update all four tanks simultaneously** with the specified changes.
4. **Clamp all tank levels to zero** if negative.
5. **Re-evaluate the comparison** for subsequent valve actions if needed.

---

## Conditional Rules

### **Valve V1 (A and B)**
- **LOW (A < B):**  
  - **A increases by 1**.  
  - **B remains unchanged**.  
  - **C and D unchanged** (confirmed in H02, H04, H06, H09).  
- **EQUAL (A = B):**  
  - **A increases by 1** (H01, H04, H09).  
  - **B remains unchanged**.  
  - **C decreases by 1**, **D increases by 1** (H01).  
- **HIGH (A > B):**  
  - **A decreases by 1** (H01, H14, H15).  
  - **B increases by 1** (H06, H09).  
  - **Conflict**: Some sources suggest B remains unchanged (H14, H15).  
  - **Unresolved**: Inconsistent behavior for HIGH comparisons (see "Unresolved Cases").

---

### **Valve V2 (B and C)**
- **LOW (B < C):**  
  - **B increases by 1** (H02, H04, H05, H09).  
  - **C remains unchanged**.  
  - **A and D decrease by 1** (H02, H04).  
- **EQUAL (B = C):**  
  - **B increases by 1** (H05).  
  - **C remains unchanged**.  
  - **A decreases by 1**, **D unchanged** (H05).  
- **HIGH (B > C):**  
  - **B decreases by 1** (H01, H05, H14).  
  - **C remains unchanged**.  
  - **A decreases by 1** (H01, H05).  
  - **Unresolved**: Conflicts in H08 (step 3) where B decreased by 1 despite B < C.

---

### **Valve V3 (C and D)**
- **LOW (C < D):**  
  - **C decreases by 1** (H03, H04, H05, H12).  
  - **D remains unchanged**.  
  - **A decreases by 1** (H04, H05).  
- **EQUAL (C = D):**  
  - **C increases by 1** (H01, H05, H09).  
  - **D remains unchanged**.  
  - **A decreases by 1**, **B decreases by 1** (H01).  
- **HIGH (C > D):**  
  - **C increases by 1** (H01, H05).  
  - **D remains unchanged**.  
  - **Unresolved**: Conflicts in H08 (step 2) where D increased by 1 despite C > D.

---

## Unresolved Cases
1. **V1 HIGH (A > B):**  
   - Conflicting rules: Some sources suggest B increases by 1 (H06, H09), others say B remains unchanged (H14, H15).  
   - **Evidence**: H01 and H14 show B unchanged, but H06 and H09 show B increases.  
   - **Resolution**: Requires further testing to determine if B's behavior depends on other factors.

2. **V2 LOW (B < C):**  
   - H08 (step 3) shows B decreased by 1 despite B < C, contradicting the general rule.  
   - **Possible Cause**: Data inconsistency or untested edge case (e.g., D's level affecting behavior).

3. **V3 LOW (C < D):**  
   - H08 (step 2) shows D increased by 1 despite C < D, conflicting with H04 and H05.  
   - **Possible Cause**: Data inconsistency or untested interaction with other tanks.

4. **V3 HIGH (C > D):**  
   - H08 (step 2) shows D increased by 1 despite C > D, conflicting with H01 and H05.  
   - **Possible Cause**: Data inconsistency or untested rule variation.

5. **V2 EQUAL (B = C):**  
   - H05 (step 2) shows B increases by 1, but H08 (step 3) shows B decreased by 1.  
   - **Unresolved**: Inconsistent behavior for EQUAL comparisons.

---

## Notes
- **Simultaneous Changes:** All four tanks are updated at once, with adjustments based on the valve's comparison.  
- **Clamping:** Tank levels are clamped to zero if negative (e.g., A=0, B=0).  
- **Generalization:** Rules apply only to the observed cases in the trajectory. Unresolved cases may behave differently.  
- **Conflicts:** When rules conflict, prioritize evidence from multiple sources (e.g., V1 LOW is consistently A+1, B unchanged).  

This skill provides a structured framework for predicting tank level changes based on valve actions and comparisons, while acknowledging unresolved ambiguities.