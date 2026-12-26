---
name: state-prediction-tk10-h01
description: |
  Skill: Valve Effects Based on Comparison
---

```markdown
### Skill: Valve Effects Based on Comparison

**Rules Supported:**
- **V1 (A, B):** When **A > B (HIGH)**, **A increases by 1**, **B remains unchanged**.
- **V2 (B, C):** When **B = C (EQUAL)**, **B decreases by 1**, **C remains unchanged**.
- **V3 (C, D):**  
  - When **C = D (EQUAL)**, **D decreases by 1**, **C remains unchanged**.  
  - When **C > D (HIGH)**, **C decreases by 1**, **D remains unchanged**.

**Unresolved Cases:**
- **V2 (B, C):** Effects for **B < C (LOW)** and **B > C (HIGH)** are not determined by the trajectory.
- **V1 (A, B):** Effects for **A = B (EQUAL)** and **A < B (LOW)** are not observed in the steps.
- **V3 (C, D):** Effect for **C < D (LOW)** is not specified in the provided data.

**Applicability:**
- The rules for V1, V2, and V3 are derived from the trajectory's steps, where specific comparisons (HIGH, EQUAL) directly map to tank-level changes.
- The unresolved cases require further observations to infer consistent patterns, as the trajectory does not cover all comparison scenarios.

**Trajectory Evidence:**
- **H01**: Steps 1–5 confirm the rules for V1, V2, and V3 under HIGH and EQUAL comparisons. The final step (V2 on EQUAL) achieves the goal, validating the derived rules.
- **Unverified Possibility**: The third step (V2 on LOW) may involve D increasing by 1, but this is inconsistent with valve assignments and lacks broader validation.
```
