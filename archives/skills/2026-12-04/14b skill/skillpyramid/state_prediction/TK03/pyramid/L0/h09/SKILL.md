---
name: state-prediction-tk03-h09
description: |
  Skill: Valve Action Effects Based on Tank Comparisons
---

### Skill: Valve Action Effects Based on Tank Comparisons

**Observed Rules:**
- **V1 (A-B):**
  - **EQUAL (A = B):** Opens to increase **A by +1** and **B by -1** (e.g., Step 2, Step 4).
  - **HIGH (A > B):** Opens to increase **A by +1** with **B unchanged** (e.g., Step 5, Step 6).
- **V3 (C-D):**
  - **EQUAL (C = D):** Opens to decrease **C by -1** with **D unchanged** (e.g., Step 1).
  - **LOW (C < D):** Opens to increase **C by +1**, **decrease A by -1**, and **increase B by +1** (e.g., Step 3, Step 8).

**Applicability:**
- The above rules are supported by **trajectory H09**, where these patterns consistently applied to reach the goal. 
- **V1** adjustments depend on the **A-B comparison**, while **V3** adjustments depend on the **C-D comparison**. 

**Unresolved Cases:**
- **V3** effects for **HIGH (C > D)** are untested in this trajectory (no such comparison occurred).
- The **A and B changes** during **V3 (LOW)** might be specific to this trajectory’s context or an anomaly, as no prior evidence links V3 to A/B adjustments. Alternative explanations (e.g., unrelated valve interactions) remain possible.

**Caveat:** Single examples do not confirm universal rules. Further testing is needed for untested scenarios (e.g., V3 with HIGH, V2 effects).
