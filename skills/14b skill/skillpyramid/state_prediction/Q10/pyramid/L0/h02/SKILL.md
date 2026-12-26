---
name: state-prediction-q10-h02
description: |
  Skill for Instance Q10
---

### Skill for Instance Q10

**Observed Rules:**

- **K1 (G):**
  - **BOTH_LEFT** (both G cards in positions 1–3):  
    Move position 6 to front, then copy positions 1–5 in order.  
    *Example:* Trajectory H02, step 4: `[6,1,2,3,4,5]`.  
  - **SPLIT** (G cards in positions 1–3 and 4–6):  
    Reverse the first three positions.  
    *Example:* Trajectory H02, step 5: `[3,2,1,4,5,6]`.  
  - **Unresolved:** Behavior for **BOTH_RIGHT** (G cards in positions 4–6) is untested.

- **K2 (B):**
  - **BOTH_RIGHT** (both B cards in positions 4–6):  
    Move position 4 to front, then copy positions 1–3 and 5–6 in order.  
    *Example:* Trajectory H02, step 1: `[4,1,2,3,5,6]`.  
  - **Unresolved:** Behavior for **BOTH_LEFT** or **SPLIT** is untested.

- **K3 (R):**
  - **SPLIT** (R cards in positions 1–3 and 4–6):  
    Move position 5 to front, then copy positions 1–4 and 6 in order.  
    *Example:* Trajectory H02, step 2: `[5,1,2,3,4,6]`.  
  - **BOTH_RIGHT** (both R cards in positions 4–6):  
    Move position 6 to position 2, then copy positions 1, 6, 3–5 in order.  
    *Example:* Trajectory H02, step 3: `[1,6,3,4,5,2]`.  
  - **Unresolved:** Behavior for **BOTH_LEFT** is untested.

**Notes:**  
- The rules above are derived from the observed transitions in trajectory H02.  
- Unresolved branches (e.g., K1/BOTH_RIGHT, K2/BOTH_LEFT/SPLIT, K3/BOTH_LEFT) remain untested in this data.  
- A single example does not confirm universal rules, so alternative explanations for untested cases are possible.
