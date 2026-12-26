---
name: state-prediction-q09-h07
description: |
  Skill for Instance Q09 with K3 Green Split delegation
---

### Skill for Instance Q09

**Supported Rules:**

- **K1 (Red):**  
  When both red cards are in the *left half* (positions 1–3), **swap positions 1 and 2**.  
  *Evidence:* Step 3 (before: [R6, R73, ...] → after: [R73, R6, ...]).

- **K2 (Blue):**  
  When blue cards are *split* (one in positions 1–3, one in 4–6), **swap positions 1 and 5**.  
  *Evidence:* Steps 1 and 5 (e.g., before: [G59, ..., B53] → after: [R6, ..., G59, B53]; before: [R73, ..., B53] → after: [B53, ..., R73]).

- **K3 (Green):**  
  - *BOTH_RIGHT* (both green cards in positions 4–6): **swap positions 2 and 4**.  
    *Evidence:* Step 2 (before: [R73, ..., G97] → after: [R6, G97, ..., R73]).  
  - *SPLIT* (one green in 1–3, one in 4–6):  
    [reuse skill: k3-green-split-rearrangement | when: SPLIT branch | provides: move left green to 4 and right green to 6]

**Unresolved Cases:**  
- K3 behavior when green cards are *BOTH_LEFT* (positions 1–3) is untested.  
- K2 behavior when blue cards are *BOTH_LEFT* or *BOTH_RIGHT* is untested.  

**Applicability:**  
Use the above rules to guide key presses based on the current positions of the inspected color’s cards. Prioritize tested cases (e.g., K2 split, K3 split/BOTH_RIGHT).
