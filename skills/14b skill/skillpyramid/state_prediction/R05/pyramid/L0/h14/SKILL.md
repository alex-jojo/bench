---
name: state-prediction-r05-h14
description: |
  Provisional Skill for Button Actions
---

### Provisional Skill for Button Actions

**Rules inferred from trajectory H14:**

- **K1 (AB):**
  - **If AB is disconnected:** Add **AB** (Observed in Step 3).
  - **If AB is indirectly connected:** Remove **AC** (Observed in Step 2).
  - **If AB is directly connected:** Add **DE** (Observed in Step 5).  
    *Note: This is a single example; other possibilities (e.g., adding other tracks) are untested.*

- **K3 (BE):**
  - **If BE is disconnected:** Add **CE** (Observed in Step 1).
  - **If BE is indirectly connected:** Add **BE** (Observed in Step 4).
  - **If BE is directly connected:** Remove **BE** (Observed in Step 6).

- **K2 (CD):**
  - **If CD is directly connected:** Remove **CD** (Observed in Step 7).
  - **If CD is indirectly connected:** Add **BC** (Observed in Step 8).  
    *Note: This is a single example; other possibilities (e.g., adding tracks involving D) are untested.*

**Applicability:**  
These rules apply to the inspection pairs defined by `inspection_pairs`. The edit targets depend on the pre-press relationship (direct/indirect/disconnected) of the inspection pair.  

**Unresolved Cases:**  
- For **K1**, the action when AB is directly connected (add DE) is untested beyond this trajectory.  
- For **K2**, the action when CD is indirectly connected (add BC) is untested beyond this trajectory.  

**Evidence:**  
- Trajectory H14 (Steps 1–8) confirms the above rules.  
- Failed reward (0) indicates the goal was not reached within the budget, but individual steps may still follow these rules.
