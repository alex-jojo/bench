---
name: state-prediction-tk11-h01
description: |
  **Skill Output:**
---

**Skill Output:**

Based on the trajectory H01, the following rules are established for valve effects:

- **V1 (A/B):**  
  - **EQUAL (A = B):** A decreases by 1, B increases by 1.  
  - **HIGH (B > A):** A increases by 1, B decreases by 1.  
  - **LOW (A > B):** B increases by 1, A remains unchanged.  

- **V2 (B/C):**  
  - **HIGH (B > C):** D decreases by 1; B and C remain unchanged.  
  - **Other comparisons (EQUAL/LOW):** No data provided; untested.  

- **V3 (C/D):**  
  - **HIGH (C > D):** C decreases by 1, D remains unchanged.  
  - **Other comparisons (EQUAL/LOW):** No data provided; untested.  

**Unresolved Cases:**  
- V2's effect for **EQUAL** or **LOW** comparisons between B and C is untested.  
- V3's effect for **EQUAL** or **LOW** comparisons between C and D is untested.  

**Supported Rules:**  
- V1's changes are fully determined by the comparison between A and B.  
- V2's effect for **HIGH** (B > C) is confirmed via trajectory step 2 (D-1).  
- V3's effect for **HIGH** (C > D) is confirmed via trajectory step 4 (C-1).  

**Unverified Possibilities:**  
- V2's behavior for **EQUAL** or **LOW** comparisons remains unconfirmed.  
- V3's behavior for **EQUAL** or **LOW** comparisons remains unconfirmed.  

**Trajectory Evidence:**  
- Step 1 (V1, EQUAL): A-1, B+1.  
- Step 2 (V2, HIGH): D-1.  
- Step 4 (V3, HIGH): C-1.  
- Step 5 (V1, LOW): B+1.  

This skill captures the confirmed rules and highlights untested scenarios, preserving alternative explanations for future data.
