---
name: state-prediction-tk12-h01
description: |
  **Skill Output:**
---

**Skill Output:**  
The observations establish the following rules for valve effects based on tank comparisons:  

- **V1 (A & B):**  
  - **LOW (A < B):** A decreases by 1, B remains unchanged.  
  - **Untested:** EQUAL (A = B) and HIGH (A > B).  

- **V2 (B & C):**  
  - **EQUAL (B = C):** C increases by 1, B remains unchanged.  
  - **LOW (B < C):** C increases by 1, D decreases by 1.  
  - **Untested:** HIGH (B > C).  

- **V3 (C & D):**  
  - **EQUAL (C = D):** C increases by 1, D remains unchanged.  
  - **HIGH (C > D):** C decreases by 1, D remains unchanged.  
  - **Untested:** LOW (C < D).  

**Tested Cases:**  
- V1's **LOW** comparison (step 5).  
- V2's **EQUAL** (step 2) and **LOW** (step 3).  
- V3's **EQUAL** (step 1) and **HIGH** (step 4).  

**Unresolved Cases:**  
- V1's **EQUAL**/**HIGH** comparisons (no data).  
- V2's **HIGH** comparison (no data).  
- V3's **LOW** comparison (no data).  

**Note:** Single examples cannot confirm universal rules. For instance, V2's **LOW** comparison (step 3) involves D's change, which is not assigned to V2, suggesting potential non-local effects. This remains unverified.
