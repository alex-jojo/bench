---
name: state-prediction-q10-h12
description: |
  Skill for Instance Q10
---

```markdown
### Skill for Instance Q10

**Supported Rules:**

1. **K1 (inspects G):**
   - **BOTH_LEFT** (both G in positions 1-3): Swap positions 1 and 6.
   - **SPLIT** (G in positions 1 and 4): Swap positions 1 and 3.

2. **K2 (inspects B):**
   - **BOTH_RIGHT** (both B in positions 4-6): Move the first B (position 4) to front, shifting others right.
   - **BOTH_LEFT** (both B in positions 1-3): Swap positions 3 and 5.

3. **K3 (inspects R):**
   - **SPLIT** (R in positions 3 and 4): Swap positions 1 and 5.
   - **BOTH_RIGHT** (both R in positions 4-6): Swap positions 2 and 6.

**Applicability:**  
These rules apply to the observed branches in trajectory H12. For example, K2's action in step 1 (BOTH_RIGHT) moved B98 to position 1, and in step 6 (BOTH_LEFT) swapped B98 and R25 between positions 3 and 5.

**Unresolved Cases:**  
- K1's behavior when G are in BOTH_RIGHT (positions 4-6) is untested.  
- K3's behavior when R are in BOTH_LEFT (positions 1-3) is untested.  

**Evidence:**  
- Trajectory H12 confirms the above rules for all tested branches.  
- No conflicting observations found.  
```
