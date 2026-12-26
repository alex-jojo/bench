---
name: state-prediction-tk01-h12
description: |
  **Skill Output:**
---

**Skill Output:**  
The trajectory demonstrates the following rules for valve operations:  

1. **V1 (A-B):**  
   - **LOW (A < B):** A decreases by 1, B increases by 1.  
   - **EQUAL (A = B):** Not observed in the trajectory.  
   - **HIGH (A > B):** Not observed.  

2. **V2 (B-C):**  
   - **LOW (B < C):** B decreases by 1, C increases by 1.  
   - **EQUAL (B = C):** C increases by 1.  
   - **HIGH (B > C):** Not observed.  

3. **V3 (C-D):**  
   - **EQUAL (C = D):** D increases by 1.  
   - **LOW (C < D):** Not observed.  
   - **HIGH (C > D):** Not observed.  

**Supported Rules:**  
- V1 and V2’s behavior is confirmed for **LOW** and **EQUAL** comparisons.  
- V3’s behavior is confirmed for **EQUAL** comparison.  

**Unresolved Cases:**  
- **HIGH** comparisons (e.g., A > B, B > C, C > D) are untested and cannot be inferred from the trajectory.  
- **EQUAL** comparisons for V1 and V2 (e.g., A = B, B = C) are only partially tested (V2’s EQUAL case is confirmed, V1’s EQUAL case is untested).  

**Trajectory ID:** H12  
**Key Observations:**  
- The goal [0,7,8,9] is achieved via V3 (C-D EQUAL → D +1) and V2 (B-C EQUAL → C +1).  
- V1’s **LOW** case (A < B) consistently reduces A and increases B.  
- All changes occur simultaneously, with no tank levels below zero.  

**Note:** This skill applies only to the observed cases. Unresolved scenarios (e.g., HIGH comparisons) require further evidence.
