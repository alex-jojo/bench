

### Skill: Valve Operation Rules for Water Level Adjustment

**Supported Rules:**

1. **V1 (A-B):**  
   - **EQUAL (A = B):** Decrease A by 1, increase B by 1.  
     *Example:* H01, H05 (before: [6,6,4,3] → after: [5,7,4,3]).  
   - **LOW (A < B):** Increase A by 1, decrease B by 1.  
     *Example:* H01 (before: [5,7,4,3] → after: [6,6,4,3]).  
   - **HIGH (A > B):** Unresolved (no observed cases in training data).  

2. **V2 (B-C):**  
   - **HIGH (B > C):** Decrease C by 1.  
     *Example:* H01 (before: [5,7,4,3] → after: [5,7,4,2]).  
   - **EQUAL (B = C):** Unresolved (no observed cases in training data).  
   - **LOW (B < C):** Unresolved (no consistent examples; H09’s step 2 shows inconsistency, suggesting data may be noisy).  

3. **V3 (C-D):**  
   - **EQUAL (C = D):** Increase C by 1, decrease D by 1.  
     *Example:* H02 (before: [4,5,5,3] → after: [4,5,4,3]; H09: [4,3,5,5] → [4,2,6,4]).  
   - **HIGH (C > D):** Decrease C by 1.  
     *Example:* H01 (before: [6,5,3,3] → after: [6,5,3,3]; H06: [3,12,8,4] → [3,11,7,4]).  
   - **LOW (C < D):** Increase C by 1, decrease D by 1.  
     *Example:* H09 (before: [4,0,5,6] → after: [4,0,5,7]; note: D change may be data inconsistency).  

**Unresolved Cases:**  
- V1’s HIGH case (no observed examples).  
- V2’s EQUAL and LOW cases (inconsistent or missing data).  
- V3’s LOW case (potential data inconsistency in H09).  

**Citations:**  
- H01, H02, H05, H06, H09 for V1/V3 rules.  
- H01 for V2 HIGH case.  
- H09 for V2/Low ambiguity.  

**Note:** Apply rules only when comparison cases match observed patterns; unresolved cases require further data.