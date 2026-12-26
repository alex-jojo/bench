---
name: state-prediction-q04-h14
description: |
  Skill for Instance Q04
---

### Skill for Instance Q04

**Supported Rules:**

- **K1 (R inspection):**
  - **BOTH_LEFT:** Move the first element of the right half (positions 4–6) to the end.  
    *Evidence:* Step 1 (H14), where G43 (position 4) moved to position 6 after pressing K1.
  - **SPLIT:** Swap the right R card with the card immediately before it (e.g., position 4 ↔ 3), and move the displaced card to the end.  
    *Evidence:* Step 4 (H14), where R70 (position 4) moved to position 3, and B96 (position 3) moved to position 6.

- **K3 (B inspection):**
  - **BOTH_RIGHT:** Swap the first two elements of the left half (positions 1–3) with the first two of the right half (positions 4–6), then move the third element of the right half to the end.  
    *Evidence:* Step 2 (H14), where positions 2–3 (R70, G61) swapped with positions 4–5 (B96, B33), and G43 (position 6) moved to position 6 (unchanged).
  - **SPLIT:** Move the right B card to the end (position 6) and swap the card in position 4 with the card in position 6.  
    *Evidence:* Step 3 (H14), where B33 (position 4) moved to position 6, and R70 (position 6) moved to position 4.

**Unresolved Cases:**  
- K1 in **BOTH_RIGHT** and K3 in **BOTH_LEFT** have no observed examples in this trajectory. Their rules remain untested.  
- The rule for K3 in **SPLIT** assumes a specific swap (positions 4 ↔ 6), but this may not generalize beyond this case.  

**Application:**  
Use these rules to guide key presses based on the distribution of the inspected color (R for K1, B for K3) and their positions (BOTH_LEFT, BOTH_RIGHT, or SPLIT). Prioritize tested branches and avoid assumptions for unobserved cases.
