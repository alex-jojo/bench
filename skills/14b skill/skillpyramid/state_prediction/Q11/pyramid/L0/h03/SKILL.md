---
name: state-prediction-q11-h03
description: |
  Skill for Instance Q11
---

### Skill for Instance Q11

**Supported Rules:**
- **K1 (Red)**: When the two red cards are **SPLIT** (one in positions 1–3, one in 4–6), the queue rearranges as `[3,1,2,4,5,6]`.  
  *Observed in step H03-1: Before `["G15","B51","R80","B55","R40","G53"]` → After `["R80","G15","B51","B55","R40","G53"]`.*

- **K2 (Green)**: When the two green cards are **SPLIT**, the queue rearranges as `[1,2,3,6,5,4]`.  
  *Observed in step H03-2: Before `["R80","G15","B51","B55","R40","G53"]` → After `["R80","G15","B51","G53","R40","B55"]`.*

- **K3 (Blue)**: When the two blue cards are **SPLIT**, the queue rearranges as `[1,3,4,5,6,2]`.  
  *Observed in steps H03-3 and H03-4: Before `["R80","B51","G53","R40","B55","G15"]` → After `["R80","G53","R40","B55","G15","B51"]`.*

**Applicability:**  
These rules apply **only when the color of the pressed key is SPLIT** (one card in positions 1–3, one in 4–6). The behavior for **BOTH_LEFT** or **BOTH_RIGHT** branches is **untested** in this trajectory.

**Unresolved Cases:**  
- No evidence exists for **K1/K2/K3** when their respective colors are **BOTH_LEFT** or **BOTH_RIGHT**.  
- The trajectory ends with a reward of 0, so the full goal state is not reached, but intermediate steps confirm the above rules.  

**Action:**  
When a key is pressed, check the branch (SPLIT/BOTH_LEFT/BOTH_RIGHT) for its color. If **SPLIT**, apply the corresponding permutation above. If **BOTH_LEFT** or **BOTH_RIGHT**, the rule is **unknown** based on this data.
