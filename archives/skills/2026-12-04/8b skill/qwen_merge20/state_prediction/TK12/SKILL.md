

# Valve Action Rules for Tank Level Changes (TK12)

## Application Procedure
1. **Identify the valve** (V1, V2, V3) and its assigned tanks (A-B, B-C, C-D).
2. **Compare the left and right tanks** (e.g., A vs. B for V1) to determine the comparison state: HIGH (left > right), EQUAL (left = right), or LOW (left < right).
3. **Apply the valve's rule** based on the comparison and tank levels, ensuring changes occur simultaneously.
4. **Clamp levels** to zero if negative.

---

## Conditional Rules

### **Valve V1 (A and B)**
- **HIGH (A > B):**  
  - **A decreases by 1**  
  - **B remains unchanged**  
  - *Supported by H01 (step 5), H06 (step 6), H13 (step 3), H16 (step 1).*
- **EQUAL (A = B):**  
  - **A decreases by 1**  
  - **B remains unchanged**  
  - *Observed in H01 (step 5) and H06 (step 1), but contradicts H03 (untested).*
- **LOW (A < B):**  
  - **A decreases by 1**  
  - **B remains unchanged**  
  - *Confirmed in H01 (step 5), H06 (step 1), and H16 (step 2).*

### **Valve V2 (B and C)**
- **HIGH (B > C):**  
  - **B decreases by 1**  
  - **C remains unchanged**  
  - *Supported by H03 (step 2), H06 (step 2), H12 (step 1), H18 (step 6).*
- **EQUAL (B = C):**  
  - **B increases by 1**  
  - **C remains unchanged**  
  - *Observed in H12 (step 3), H18 (step 4), but contradicts H01 (step 2).*
- **LOW (B < C):**  
  - **C decreases by 1**  
  - **B remains unchanged**  
  - *Supported by H03 (step 4), H12 (step 4), H18 (step 5).*

### **Valve V3 (C and D)**
- **HIGH (C > D):**  
  - **C decreases by 1**  
  - **D remains unchanged**  
  - *Confirmed in H01 (step 1), H03 (step 1), H06 (step 2), H12 (step 5), H18 (step 3).*
- **EQUAL (C = D):**  
  - **C increases by 1**  
  - **D remains unchanged**  
  - *Observed in H01 (step 2), H03 (step 1), H12 (step 3), H18 (step 4).*
- **LOW (C < D):**  
  - **D decreases by 1**  
  - **C remains unchanged**  
  - *Supported by H03 (step 1), H12 (step 5), H18 (step 5).*

---

## Unresolved Cases
- **V1 when A = B:**  
  - **Conflict:** H01 and H06 suggest A decreases by 1, while H03 states no change.  
  - **Evidence:** H01 and H06 provide direct examples, but H03 lacks data.
- **V2 when B = C:**  
  - **Conflict:** H01 shows C increases by 1, while H03 and H06 suggest no change.  
  - **Evidence:** H01’s step 2 contradicts other sources.
- **V3 when C < D:**  
  - **Conflict:** H03 and H12 show D decreases by 1, but H01 and H18 show no change.  
  - **Evidence:** H03’s step 1 and H12’s step 5 support D decreases.

---

## Notes
- **Simultaneous Changes:** All tank modifications occur at once.  
- **Zero Clamping:** If a tank’s level drops below zero, it is set to zero.  
- **Unverified Scenarios:** Rules for untested comparisons (e.g., V1’s LOW, V2’s EQUAL) remain uncertain.  
- **Trajectory Consistency:** Rules are validated by observed steps in H01, H06, H12, and H18 but may vary in other contexts.  

This skill applies to the benchmark instance (TK12) and is derived from multiple trajectories. Unresolved cases require further experimentation.