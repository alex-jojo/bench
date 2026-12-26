---
name: state-prediction-q01-h20
description: |
  Provisional Skill for Instance Q01
---

### Provisional Skill for Instance Q01

**Supported Rules:**

- **K1 (Red):**
  - **BOTH_LEFT**: Swap the two red cards in positions 1–3 (e.g., step 5: [R43, R47] → [R47, R43]).
  - **SPLIT**: Move the right red card to position 1 (e.g., step 3: R47 at position 4 → position 1; step 4: R43 at position 4 → position 2).
  - **BOTH_RIGHT**: Swap the two red cards in positions 4–6 (untested in this trajectory).

- **K2 (Blue):**
  - **SPLIT**: Move the left blue card to position 1 (e.g., step 1: B90 at position 4 → position 1).

- **K3 (Green):**
  - **SPLIT**: Move the right green card to position 6 (e.g., step 2: G65 at position 4 → position 6).
  - **BOTH_RIGHT**: Swap the two green cards in positions 4–6 (e.g., step 6: [G42, G65] → [G65, G42]).

**Unresolved Cases:**
- **K1 (Red):** Behavior when both red cards are in positions 4–6 (BOTH_RIGHT) or when split and the front is already a red card (e.g., step 4).
- **K2 (Blue):** Behavior when both blue cards are in positions 1–3 (BOTH_LEFT) or 4–6 (BOTH_RIGHT).
- **K3 (Green):** Behavior when both green cards are in positions 1–3 (BOTH_LEFT).

**Trajectory Evidence:**
- **H20** confirms the rules for K1 (BOTH_LEFT, SPLIT), K2 (SPLIT), and K3 (SPLIT, BOTH_RIGHT).  
- **Untested possibilities** include K1's BOTH_RIGHT, K2's BOTH_LEFT/RIGHT, and K3's BOTH_LEFT.  

**Applicability:**  
Apply the supported rules based on the current positions of the target color's cards. Avoid assumptions about untested cases.
