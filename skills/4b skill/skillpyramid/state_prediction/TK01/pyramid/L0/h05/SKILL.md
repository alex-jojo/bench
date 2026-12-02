---
name: state-prediction-tk01-h05
description: |
  **Skill Output:**
---

**Skill Output:**  
The trajectory H05 establishes the following rules for valve effects:  
- **V1 (A/B):** When A = B (EQUAL), B increases by +1 (A remains unchanged).  
- **V2 (B/C):**  
  - When B = C (EQUAL), C increases by +1 (B remains unchanged).  
  - When B < C (LOW), B decreases by -1 and C increases by +1.  
- **V3 (C/D):** When C > D (HIGH), C increases by +1 (D remains unchanged).  

**Supported Rules:**  
- V1's EQUAL case (A=B) → B+1.  
- V2's EQUAL (B=C) → C+1; LOW (B<C) → B-1, C+1.  
- V3's HIGH (C>D) → C+1.  

**Unverified Cases:**  
- V2's HIGH (B>C) or V1's HIGH (A>C) or LOW (A<B) cases are untested.  
- V3's EQUAL (C=D) or LOW (C<D) cases are untested.  

**Notes:**  
The observed steps confirm the above rules for the specific comparisons in H05. Other scenarios (e.g., B>C for V2) remain unresolved and require further evidence.
