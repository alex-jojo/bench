

# Skill: Valve Effects Based on Tank Comparisons (Instance: TK09)

## Application Procedure
1. **Identify the active valve** (V1, V2, or V3) and its assigned tanks.
2. **Compare the assigned tanks** using the following criteria:
   - **HIGH**: Left tank > Right tank
   - **EQUAL**: Left tank = Right tank
   - **LOW**: Left tank < Right tank
3. **Apply the valve's effect** based on the comparison result and the rules below.
4. **Cap all tank levels at zero** if any result is negative.

---

## Conditional Rules

### **Valve V1 (A & B)**
- **LOW (A < B)**:  
  - **A**: 0  
  - **B**: -1  
  - **C**: 0  
  - **D**: 0  
  *Example: [1,2,3,11] → [1,1,3,11]*  
- **EQUAL (A = B)**:  
  - **A**: 0  
  - **B**: 0  
  - **C**: -1  
  - **D**: 0  
  *Example: [1,1,2,11] → [1,1,1,11]*  
- **HIGH (A > B)**:  
  - **A**: 0  
  - **B**: -1  
  - **C**: +1  
  - **D**: +1  
  *Example: [3,2,2,9] → [3,1,3,10]*  
  **Note**: Conflicting evidence exists (e.g., H05 shows C/D changes, but this may be an error or unverified rule).

---

### **Valve V2 (B & C)**
- **LOW (B < C)**:  
  - **B**: 0  
  - **C**: 0  
  - **D**: +1  
  *Example: [1,2,3,11] → [1,2,3,12]*  
  **Note**: Conflicting evidence exists (e.g., H06 shows D increases when B < C, but this contradicts the valve's assigned tanks B & C).  
- **EQUAL (B = C)**:  
  - **B**: 0  
  - **C**: +1  
  - **D**: 0  
  *Example: [3,2,2,9] → [2,2,3,9]*  
- **HIGH (B > C)**:  
  - **B**: +1  
  - **C**: -1  
  - **D**: 0  
  *Example: [3,2,2,9] → [3,3,1,9]*  
  **Note**: H06 shows inconsistent behavior in step 5 (B > C but C remains unchanged).

---

### **Valve V3 (C & D)**
- **LOW (C < D)**:  
  - **C**: 0  
  - **D**: +1  
  *Example: [2,2,3,9] → [1,2,3,10]*  
- **EQUAL (C = D)**:  
  - **C**: +1  
  - **D**: 0  
  *Example: [3,2,2,9] → [2,2,3,9]*  
- **HIGH (C > D)**:  
  - **C**: +1  
  - **D**: 0  
  *Example: [3,2,2,9] → [3,2,3,9]*  
  **Note**: H05 shows conflicting behavior (C > D but D increases, which contradicts the valve's assignment).

---

## Unresolved Cases
1. **V1 (HIGH)**:  
   - Conflicting evidence exists (H02 and H05 suggest C/D changes, but this may be an error or unverified rule).  
2. **V2 (HIGH or EQUAL)**:  
   - No consistent rules for B > C or B = C. H06 shows inconsistent behavior in step 5.  
3. **V3 (LOW or EQUAL)**:  
   - H05 and H06 show conflicting behavior for C > D (D increases instead of C).  
4. **V2 (LOW)**:  
   - H06 shows D increases when B < C, which contradicts the valve's assigned tanks B & C.  
5. **V1 (EQUAL)**:  
   - H07 and H15 show C decreases when A = B, which is not aligned with V1's assigned tanks A & B.  

---

## Notes
- All changes are applied **simultaneously**.  
- Tanks are **capped at zero** if any level becomes negative.  
- The rules are derived from the provided trajectory but may require further validation for untested cases.  
- Conflicts in the data (e.g., H05, H06, H19) indicate potential errors or unaccounted rules.