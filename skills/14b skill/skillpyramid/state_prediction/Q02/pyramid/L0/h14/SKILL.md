---
name: state-prediction-q02-h14
description: |
  Provisional Skill for Instance Q02
---

### Provisional Skill for Instance Q02

**Supported Rules:**
- **K3 (R):** When both red cards are in the left half (positions 1–3), pressing K3 swaps their positions.  
  *Evidence:* Step 5 of H14: Initial positions R79 (1) and R63 (3) → swapped to R63 (1) and R79 (2) after K3 press.

**Untested Possibilities:**
- **K1 (B):** When both blue cards are in the right half (positions 4–6), pressing K1 may move one to the left half and reposition the other.  
  *Observation:* Step 3 of H14: B52 (position 4) and B99 (position 5) → B52 moved to position 3 (left half), B99 to position 4.  
  *Unresolved:* No prior confirmation of this behavior; could be a one-time effect or part of a broader rule.

- **K2 (G):** When both green cards are in the right half (positions 4–6), pressing K2 may move one to the front (position 1) while shifting other cards.  
  *Observation:* Step 1 of H14: G58 (position 5) and G43 (position 6) → G58 moved to position 1.  
  *Unresolved:* No evidence for split or left-half cases; behavior might vary.

**Unruled Cases:**
- **K1 (B):** Effects when both blue cards are in the left half (BOTH_LEFT) or split (one in left, one in right).  
- **K2 (G):** Effects when both green cards are in the left half (BOTH_LEFT) or split.  
- **K3 (R):** Effects when both red cards are split or in the right half (BOTH_RIGHT).

**Caveat:** The trajectory does not confirm universal rules (e.g., "always swap" or "never move"). These observations are provisional and require further testing.  

**Trajectory Reference:** H14 (steps 1–5).
