

# Valve Effects Skill: TK01 Instance

## Application Procedure
When a valve is opened, compare the levels of its assigned tanks:
- **V1 (A/B):** Compare A and B. Apply the effect based on the comparison result.
- **V2 (B/C):** Compare B and C. Apply the effect based on the comparison result.
- **V3 (C/D):** Compare C and D. Apply the effect based on the comparison result.

All changes occur simultaneously. If a tank's level drops below zero, set it to zero.

---

## Conditional Rules

### **V1 (A and B)**
- **HIGH (A > B):**  
  - **A +1**  
  - **B 0**  
  - **Confirmed in steps 1, 4, and 5 (with conflicting evidence in step 5).**  
- **EQUAL (A = B):**  
  - **B +1**  
  - **A 0**  
  - **Confirmed in H02, H03, and H07.**  
- **LOW (A < B):**  
  - **A -1**  
  - **B +1**  
  - **Confirmed in H03, H06, and H07.**  
- **Unresolved:**  
  - **V1's HIGH effect may vary under specific tank levels (e.g., step 5).**

---

### **V2 (B and C)**
- **HIGH (B > C):**  
  - **B +1**  
  - **C 0**  
  - **Confirmed in H01, H02, H05, and H07.**  
- **EQUAL (B = C):**  
  - **C +1**  
  - **B 0**  
  - **Confirmed in H02, H03, and H07.**  
- **LOW (B < C):**  
  - **B -1**  
  - **C +1**  
  - **Confirmed in H01, H02, H03, H05, and H07.**  
- **Unresolved:**  
  - **V2's HIGH effect may vary under specific tank levels (e.g., step 2 in H02).**

---

### **V3 (C and D)**
- **HIGH (C > D):**  
  - **C +1**  
  - **D 0**  
  - **Confirmed in H01, H03, H05, H07, and H13.**  
- **EQUAL (C = D):**  
  - **D +1**  
  - **C 0**  
  - **Confirmed in H02, H03, H06, and H13.**  
- **LOW (C < D):**  
  - **C -1**  
  - **D +1**  
  - **Confirmed in H01, H03, H06, and H13.**  
  - **Unconfirmed in H06 (step 6: C 0, D +1).**  
- **Unresolved:**  
  - **V3's LOW effect may depend on additional factors (e.g., step 6 in H06).**

---

## Resolved Cases
- **V2's HIGH (B > C):** Consistently +1 to B, 0 to C (confirmed in H01, H02, H05, H07).  
- **V3's HIGH (C > D):** Consistently +1 to C, 0 to D (confirmed in H01, H03, H05, H07, H13).  
- **V1's EQUAL (A = B):** Consistently +1 to B (confirmed in H02, H03, H07).  
- **V2's LOW (B < C):** Consistently -1 to B, +1 to C (confirmed in H01, H02, H03, H05, H07).  

---

## Unresolved Cases
1. **V1's HIGH effect:** Conflicting evidence in step 5 of H01 (no change vs. +1 to A).  
2. **V3's LOW effect:** Step 6 of H06 shows 0 to C, +1 to D instead of -1 to C, +1 to D.  
3. **V2's HIGH effect:** Step 2 of H02 shows A increases by 1 (unrelated to V2).  
4. **V1's LOW effect:** Confirmed in H03, H06, H07, but untested in H01.  
5. **V3's EQUAL effect:** Confirmed in H02, H03, H06, H13, but untested in H01.  

---

## Notes
- All changes apply simultaneously to the two tanks of the opened valve.  
- Negative tank levels are clamped to zero.  
- The final goal state [1,6,0,7] (H11) and [9,6,4,9] (H13) are achieved through consistent valve behavior.  
- The trajectory in H02 shows an inconsistency where A increases without V1 being opened.  

This skill reflects the observed patterns and highlights unresolved cases requiring further data.