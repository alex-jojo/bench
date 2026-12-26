---
name: state-prediction-q10-h20
description: |
  Provisional Skill for Instance Q10
---

### Provisional Skill for Instance Q10

#### Observed Rules:
- **K2 (Blue)**:  
  When **split** (one Blue card in positions 1–3, one in 4–6), pressing K2 **moves the left Blue up one position** and **the right Blue down one position**.  
  - *Evidence*: Steps 2–4 of trajectory H20.  
  - Example:  
    Before: `[R41, G88, **B47**, G7, **B40**, R40]` → After: `[R41, **B47**, G7, **B40**, R40, G88]` (B47 moves from pos 3→2, B40 from 5→4).

- **K3 (Red)**:  
  When **both Red cards are in the left half** (positions 1–3), pressing K3 **moves the first Red card to the end**.  
  - *Evidence*: Step 5 of trajectory H20.  
    Before: `[R41, B40, **R40**, ...]` → After: `[B40, **R40**, ..., **R41**]` (R41 moved from pos 1→6).

#### Unresolved Cases:
- **K1 (Green)**:  
  Only one example exists (step 1 of H20), where both Green cards were in the left half. The effect was `[G88, B47, G7, ...]` → `[R41, G88, B47, G7, ...]`. This suggests a **swap between first and last cards**, but insufficient data to confirm.  
  - *Untested*: Behavior when Green cards are split or both in the right half.

- **K3 (Red)**:  
  The effect when **split** (e.g., one Red in left, one in right) is untested. Step 6 of H20 shows a split case but the action’s effect (moving left Red up one) is speculative.

#### Applicability:
- Apply the **K2 split rule** and **K3 left-half rule** in future tasks.  
- Avoid assuming K1 or K3 rules in untested scenarios (e.g., K1 split, K3 split).  

#### Trajectory Cited:
- **H20**: Demonstrates K2 split behavior and K3 left-half behavior.
