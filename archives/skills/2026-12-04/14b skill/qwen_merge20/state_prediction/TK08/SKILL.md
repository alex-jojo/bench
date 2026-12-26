

### Skill: Valve Action Effects Based on Tank Comparisons

**Application Procedure:**
1. **Identify the valve (V1, V2, or V3) that is opened.**
2. **Compare the assigned tanks for the valve:**
   - **V1:** Compare A (left) and B (right).
   - **V2:** Compare B (left) and C (right).
   - **V3:** Compare C (left) and D (right).
3. **Determine the comparison result (HIGH, EQUAL, or LOW).**
4. **Apply the corresponding changes from the rules below.**
5. **Clamp any tank level below zero to zero.**

---

### **Conditional Rules**

#### **V1 (A-B):**
- **LOW (A < B):**  
  - **B:** -1  
  - **D:** +1  
  - **A, C:** 0  
  *(Supported by H01, H03, H04, H05, H07, H11, H12, H13, H14, H15, H16, H17, H18, H20)*

- **EQUAL (A = B):**  
  - **A:** +1  
  - **B:** -1  
  - **C:** -1  
  - **D:** 0  
  *(Supported by H01, H08, H12, H13, H15, H18)*

- **HIGH (A > B):**  
  - **B:** +1  
  - **A, C, D:** 0  
  *(Supported by H01, H08, H15, H18)*

---

#### **V2 (B-C):**
- **HIGH (B > C):**  
  - **A:** -1  
  - **B:** +1  
  - **C:** -1  
  - **D:** 0  
  *(Supported by H01, H04, H05, H07, H11, H13, H14, H16, H18, H19)*

- **EQUAL (B = C):**  
  - **A:** -1  
  - **B:** -1  
  - **C, D:** 0  
  *(Supported by H02, H03, H10, H13, H16)*

- **LOW (B < C):**  
  - **B:** -1  
  - **A, C, D:** 0  
  *(Supported by H02, H03, H04, H10, H13, H14, H15, H16, H17, H18, H19, H20)*

---

#### **V3 (C-D):**
- **LOW (C < D):**  
  - **A:** -1  
  - **C:** -1  
  - **D:** +1  
  - **B:** 0  
  *(Supported by H01, H03, H04, H05, H07, H11, H14, H16)*  
  **Note:** Some sources (e.g., H15, H17, H19, H20) omit the **A-1** change, but this is the most consistent rule.

- **EQUAL (C = D):**  
  - **A:** +1  
  - **B, C, D:** 0  
  *(Supported by H03, H06, H12, H13, H16)*

- **HIGH (C > D):**  
  - **D:** -1  
  - **A, C:** 0  
  *(Supported by H06, H10, H11, H15, H17, H18, H19)*  
  **Note:** Some sources (e.g., H07, H08, H14) suggest **A-1 and D-1**, but this is a conflicting case.

---

### **Unresolved Cases**
1. **V3 (LOW):**  
   - **Conflict:** Some sources omit the **A-1** change. Apply **A-1, C-1, D+1** as the most supported rule, but further testing is required to confirm consistency.

2. **V3 (HIGH):**  
   - **Conflict:** Some sources suggest **A-1 and D-1**, while others only **D-1**. Apply **D-1** as the most common rule, but this remains unverified.

3. **V2 (EQUAL):**  
   - **Variation:** While most sources confirm **A-1, B-1**, some may have different effects (e.g., H06's V3 EQUAL rule). This rule is supported but not universally tested.

4. **V1 (EQUAL):**  
   - **Variation:** Some sources (e.g., H15) omit the **C-1** change. Apply **A+1, B-1, C-1** as the most consistent rule.

5. **V2 (HIGH):**  
   - **Variation:** H19 step 6 shows an untested **A-1** change. Apply **A-1, B+1, C-1** as the most supported rule.

6. **V3 (EQUAL):**  
   - **Limited Evidence:** Only a few sources (H03, H06, H12) confirm **A+1**. This rule is provisional.

---

### **Clamping Rule**
- **If any tank level would drop below zero after applying changes, set it to zero.**  
  *(Example: If A = 0 and the rule requires A-1, set A to 0.)*

---

### **Applicability**
- These rules apply to the **observed comparison states** in the provided sources.  
- **Untested scenarios** (e.g., V3 HIGH with A-1, V2 EQUAL with B-1 only) require further validation.  
- Avoid assuming effects for untested valve-comparison pairs (e.g., V1 HIGH with A > B and C-1 changes).