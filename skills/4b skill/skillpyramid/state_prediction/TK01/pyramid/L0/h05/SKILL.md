---
name: state-prediction-tk01-h05
description: |
  **Skill Output:**
---

**Skill Output:**  
The supported rules for the instance are:  
- **V1 (A/B):**  
  - **EQUAL** (A = B): Δ = [0, +1, 0, 0] (Step 3).  
- **V2 (B/C):**  
  - **EQUAL** (B = C): Δ = [0, 0, +1, 0] (Step 1).  
  - **LOW** (B < C): Δ = [0, -1, +1, 0] (Steps 2, 4).  
- **V3 (C/D):**  
  - **HIGH** (C > D): Δ = [0, 0, +1, 0] (Steps 5, 6).  

**Unresolved Cases:**  
- **V2 (B/C):** HIGH (B > C) not tested.  
- **V3 (C/D):** EQUAL (C = D) or LOW (C < D) not tested.  
- **V1 (A/B):** HIGH (A > B) or LOW (A < B) not tested.  

**Trajectory Evidence:**  
- **H05** steps confirm the rules for EQUAL (V1, V2, V3) and LOW (V2).  
- **Unverified scenarios** (e.g., V2 HIGH, V3 EQUAL/LOW, V1 HIGH/LOW) remain untested, as no steps in the trajectory trigger them.  

**Note:** The rules are derived from the observed steps, but untested cases may have alternative behaviors not captured here.
