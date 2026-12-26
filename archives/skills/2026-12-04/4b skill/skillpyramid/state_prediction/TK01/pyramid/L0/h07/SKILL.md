---
name: state-prediction-tk01-h07
description: |
  **Skill Output:**
---

**Skill Output:**  
The observed trajectory establishes the following valve effects:  

- **V1 (A, B):**  
  - **EQUAL (A = B):** B increases by +1, A remains unchanged.  
  - **HIGH (B > A):** A decreases by -1, B increases by +1.  
  - **LOW (A > B):** Unobserved.  

- **V2 (B, C):**  
  - **EQUAL (B = C):** C increases by +1, B remains unchanged.  
  - **HIGH (C > B):** Unobserved.  
  - **LOW (B < C):** Unobserved.  

- **V3 (C, D):**  
  - **HIGH (C > D):** C increases by +1, D remains unchanged.  
  - **EQUAL (C = D):** Unobserved.  
  - **LOW (D > C):** Unobserved.  

**Rules Supported:**  
- Valves apply fixed changes based on pre-opening comparisons (EQUAL, HIGH, LOW).  
- Changes are applied simultaneously to the two tanks, with no tank allowed to drop below zero.  

**Unresolved Cases:**  
- **V2** and **V3** have untested scenarios (e.g., HIGH/Low comparisons).  
- **V1**’s **LOW** case is unobserved.  

**Evidence:**  
- Trajectory ID: `H07`  
- Steps 1, 3, 4, 5, 6 confirm the above rules for observed comparisons.  
- No evidence rules out alternative effects for untested cases (e.g., V2’s HIGH or LOW).  

**Note:** The skill reflects only the observed data; untested scenarios remain open to future evidence.
