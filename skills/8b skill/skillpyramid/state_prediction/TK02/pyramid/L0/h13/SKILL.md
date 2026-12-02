---
name: state-prediction-tk02-h13
description: |
  Skill: Valve Effects Based on Tank Comparisons
---

### Skill: Valve Effects Based on Tank Comparisons

**Supported Rules:**
- **Valve V1 (A and B):**
  - **HIGH (A > B):** A decreases by 1, B increases by 1.
  - **EQUAL (A == B):** B increases by 1.
  - **LOW (A < B):** A increases by 1, B decreases by 1.
- **Valve V2 (B and C):**
  - **HIGH (B > C):** B decreases by 1, C increases by 1.
  - **EQUAL (B == C):** C increases by 1.
  - **LOW (B < C):** B decreases by 1, C increases by 1.
- **Valve V3 (C and D):**
  - **HIGH (C > D):** C decreases by 1, D increases by 1.
  - **EQUAL (C == D):** D increases by 1.
  - **LOW (C < D):** C decreases by 1, D increases by 1.

**Applicability:**
- These rules align with observed changes in **trajectories H13** for steps where comparisons match the rules (e.g., V2's equal case in step 1, V3's low case in step 2). However, discrepancies exist in steps involving **V1** and **V2** (e.g., step 3 and 6), suggesting potential data inconsistencies or untested edge cases.

**Unresolved Cases:**
- **Step 3 (V1, A=7, B=6):** Expected A=6, B=7 (HIGH), but observed B=6. This may indicate an error in the data or an untested rule where B remains unchanged when A > B.
- **Step 6 (V2, B=6, C=5):** Expected B=5, C=6 (HIGH), but observed B=5, C=5. This suggests possible rule variations or additional constraints not captured by the current model.

**Conclusion:**
The rules are validated for certain cases but require further testing to resolve inconsistencies. The skill provides a foundation for predicting changes based on comparisons, while acknowledging unresolved scenarios.
