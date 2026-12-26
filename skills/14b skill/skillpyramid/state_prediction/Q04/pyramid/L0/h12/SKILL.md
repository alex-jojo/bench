---
name: state-prediction-q04-h12
description: |
  Skill for Instance Q04
---

### Skill for Instance Q04

**Supported Rules:**
- **K3 (B) - BOTH_LEFT:** Rotates the first three positions **left once**.  
  *Evidence:* In trajectory H12, step 4: before `[G24, B10, B97, ...]` → after `[B97, G24, B10, ...]`.  
- **K1 (R) - BOTH_RIGHT:** Swaps the **first and last** positions of the queue.  
  *Evidence:* In trajectory H12, step 5: before `[B97, ..., R48]` → after `[R48, ..., B97]`.

**Applicability:**
- These rules apply **only** when the two cards of the inspected color are in the specified branch (BOTH_LEFT for K3, BOTH_RIGHT for K1).  
- **Unresolved cases:**  
  - K1 with SPLIT (step 3) and K2 with SPLIT/BOTH_RIGHT (steps 1–2) lack sufficient evidence to define a rule.  
  - No observations for K1/BOTH_LEFT or K2/BOTH_LEFT/SPLIT.  

**Unconfirmed Possibilities:**  
- Other rearrangements for K2 or K1 in untested branches may exist but are not supported by this trajectory.  

**Caveat:**  
A single trajectory cannot confirm universal rules; further testing is needed for untested branches.  

---  
*Trajectory ID: H12*
