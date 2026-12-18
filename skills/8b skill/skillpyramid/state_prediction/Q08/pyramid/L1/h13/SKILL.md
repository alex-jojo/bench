---
name: state-prediction-q08-h13
description: |
  Skill: Key-Specific Rearrangement Rules with Position-Based Logic
---

### Skill: Key-Specific Rearrangement Rules with Position-Based Logic

**Supported Rules:**

1. **Key K2 (Red):**
   - **Case: BOTH_LEFT** (both red cards in positions 1–3)  
     - **Rule:** [reuse skill: card-position-based-rearrangement | when: both-left | provides: right-shift]  
     - **Example:** In trajectory H13, initial red cards at positions 1 (R37) and 3 (R68) shifted to positions 2 and 4 after pressing K2.

2. **Key K3 (Blue):**
   - **Case: SPLIT** (one blue card in positions 1–3, one in 4–6)  
     - **Rule:** [reuse skill: card-position-based-rearrangement | when: split | provides: left-right-shift]  
     - **Example:** In trajectory H13, blue cards at positions 3 (B45) and 5 (B24) shifted to positions 4 and 6 after pressing K3.  
   - **Case: BOTH_RIGHT** (both blue cards in positions 4–6)  
     - **Rule:** [reuse skill: card-position-based-rearrangement | when: both-right | provides: left-rotate]  
     - **Example:** In trajectory H13, pressing K3 with blue cards at positions 4 (B45) and 6 (B24) rotated the first three elements left, transforming [G35, G46, R37] → [R37, G35, G46].

**Unresolved Cases:**
- **Key K3 (Blue):** No evidence for **BOTH_LEFT** (both blue cards in positions 1–3).  
- **Key K2 (Red):** No evidence for **SPLIT** or **BOTH_RIGHT** scenarios.  

**Observations:**
- The rules are consistent with the trajectory's steps and terminal success (goal reached).  
- Pressing K3 with **BOTH_RIGHT** repeatedly rotated the first three positions left, confirming the rule.  
- The rules apply only to the observed cases and cannot be generalized without further data.  

**Citations:**
- Trajectory H13: Steps 1–4 demonstrate the rules for K2 (BOTH_LEFT) and K3 (SPLIT, BOTH_RIGHT).  
- Terminal reward of 1 confirms the goal was achieved via these rules.
