---
name: state-prediction-tk01-h08
description: |
  **Skill Output:**
---

**Skill Output:**  
The trajectory H08 establishes the following rules for valve effects based on tank comparisons:  

- **V3 (C/D):**  
  - **LOW (C < D):** C decreases by 1, D increases by 1.  
  - **HIGH (C > D):** C increases by 1, D remains unchanged.  
  - **EQUAL (C = D):** Untested (no data).  

- **V2 (B/C):**  
  - **EQUAL (B = C):** C increases by 1, B remains unchanged.  
  - **LOW (B < C):** B decreases by 1, C increases by 1.  
  - **HIGH (B > C):** Untested (no data).  

- **V1 (A/B):**  
  - **HIGH (A > B):** A increases by 1, B remains unchanged.  
  - **EQUAL (A = B) or LOW (A < B):** Untested (no data).  

**Unresolved Cases:**  
- V1's effect for EQUAL or LOW comparisons remains untested.  
- V2's effect for HIGH comparisons (B > C) is untested.  
- V3's effect for EQUAL comparisons (C = D) is untested.  

**Evidence Rules Out:**  
- V3 cannot have a different effect for EQUAL comparisons (no observed cases).  
- V2 cannot have a different effect for HIGH comparisons (no observed cases).  
- V1 cannot have a different effect for EQUAL or LOW comparisons (no observed cases).  

**Conclusion:**  
The observed rules apply to the tested cases, but untested scenarios (e.g., EQUAL comparisons for V1/V2/V3) remain possible. Future steps must account for these uncertainties.
