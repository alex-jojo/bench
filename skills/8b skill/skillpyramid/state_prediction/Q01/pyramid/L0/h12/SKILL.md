---
name: state-prediction-q01-h12
description: |
  Skill:
---

### Skill:  
**Key Actions Based on Color Positions**  
- **K1 (Red, R):** When the two R cards are split (one in left half, one in right), press K1 to move the **right R to the front**, displacing other cards rightward.  
- **K2 (Blue, B):**  
  - If both B cards are in the **left half**, press K2 to move the **right B to the end** of the queue.  
  - If split (one in left, one in right), press K2 to **swap the two B cards**.  
- **K3 (Green, G):** When both G cards are in the **right half**, press K3 to **swap their positions**.  

**Applicability:**  
These rules are validated by trajectory **H12**, where K1, K2, and K3 actions resolved the queue to the goal state.  
**Unresolved Cases:**  
- For K3, the behavior when G cards are split (one in left, one in right) is untested.  
- For K2, the rule for split cases (swapping B cards) is supported here but may vary in other contexts.  

**Citation:**  
Trajectory **H12** demonstrates these rules in action, achieving the goal within the budget.
