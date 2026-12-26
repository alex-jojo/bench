---
name: state-prediction-tk02-h09
description: |
  Skill: Valve Action Rules Based on Comparison
---

### Skill: Valve Action Rules Based on Comparison

**Rules for Each Valve:**

- **V1 (A and B):**
  - **HIGH (A > B):** A decreases by 1, B increases by 1.
  - **LOW (A < B):** A increases by 1, B remains the same.
  - **EQUAL (A = B):** A increases by 1, B remains the same.

- **V2 (B and C):**
  - **HIGH (B > C):** B decreases by 1, C increases by 1.
  - **LOW (B < C):** B increases by 1, C remains the same.
  - **EQUAL (B = C):** B increases by 1, C remains the same.

- **V3 (C and D):**
  - **HIGH (C > D):** C increases by 1, D remains the same.
  - **LOW (C < D):** C increases by 1, D decreases by 1.
  - **EQUAL (C = D):** C increases by 1, D remains the same.

**Applicability:**  
These rules are derived from observed trajectory data (e.g., steps in H09). For example, V1's action in step 1 (EQUAL) increases A by 1, while in step 3 (HIGH) it balances A and B. Similarly, V3's action in steps 2, 5, and 8 (HIGH) increases C by 1 without changing D. The rules assume the valve's effect is deterministic and applied simultaneously to connected tanks.

**Unresolved Cases:**  
- **V3's LOW scenario (C < D):** Not observed in the data. The rule assumes C increases by 1 and D decreases by 1, but this requires validation with additional examples.  
- **V2's HIGH scenario (B > C):** Not directly observed in the data, but inferred from the pattern of balancing (e.g., step 3 for V1).  

**Evidence:**  
- **Trajectory H09** confirms these rules for all observed cases.  
- **Untested Possibilities:** The rules for V3's LOW and V2's HIGH may differ, but the current data does not rule them out.  

**Conclusion:**  
The skill provides a consistent framework for predicting tank level changes based on valve actions and comparisons. While some edge cases remain untested, the rules align with the given trajectory and can be applied to future instances.
