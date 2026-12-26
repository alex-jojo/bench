---
name: state-prediction-q01-h07
description: |
  Provisional Skill for Instance Q01
---

### Provisional Skill for Instance Q01

**Key Rules Identified:**

- **K1 (Red):**
  - **BOTH_LEFT**: Swap the two red cards.  
    *Evidence*: Step 5 (before: R13 at 1, R96 at 2 → after: R96 at 1, R13 at 2).  
  - **SPLIT**: Move the right red card to the front, shifting the left red card to the next position.  
    *Evidence*: Step 3 (before: R13 at 1, R96 at 4 → after: R96 at 1, R13 at 2).  

- **K2 (Blue):**
  - **BOTH_LEFT**: Move the right blue card to the end.  
    *Evidence*: Step 1 (before: B1 at 2, B40 at 3 → after: B40 moved to position 6).  

- **K3 (Green):**
  - **SPLIT**: Move the right green card to the end.  
    *Evidence*: Step 2 (before: G34 at 3, G89 at 4 → after: G89 moved to position 6).  
  - **BOTH_RIGHT**: Swap the two green cards.  
    *Evidence*: Steps 4 and 6 (before: G34 at 4, G89 at 6 → after: G89 at 4, G34 at 6).  

**Unresolved Cases:**  
- No evidence for K1 when both red cards are in **BOTH_RIGHT**.  
- No evidence for K2 when blue cards are in **SPLIT** or **BOTH_RIGHT**.  
- No evidence for K3 when green cards are in **BOTH_LEFT**.  

**Applicability:**  
Apply the above rules based on the positions of the inspected color's cards in the queue. Unobserved branches remain untested and may require further data.  

**Trajectory Reference:**  
- *H07* confirms all observed rules.
