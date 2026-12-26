---
name: state-prediction-q11-h12
description: |
  Skill for Instance Q11
---

### Skill for Instance Q11

**Supported Rules:**
- **K3 (B) with SPLIT**: When both B cards are in different halves, move the left B to position 6 and the right B to position (current position - 1), with other cards shifting accordingly.  
  - Observed in steps H12-1, H12-2, H12-3.  
- **K2 (G) with BOTH_LEFT**: When both G cards are in the first three positions, move the first G to position 2, the second G to position 4, and the first card to the last card's position.  
  - Observed in step H12-4.  
- **K1 (R) with SPLIT**: When both R cards are in different halves, rotate the first three positions (1→2→3→1).  
  - Observed in step H12-6.  

**Applicability:**  
- Use these rules when the key's inspected color has cards in the specified branch (BOTH_LEFT, SPLIT, or BOTH_RIGHT).  
- For untested branches (e.g., K1 with BOTH_LEFT, K2 with SPLIT), no evidence exists to define their behavior.  

**Unresolved Cases:**  
- No observations for K1 with BOTH_LEFT or K2 with SPLIT.  
- K3 with BOTH_LEFT or BOTH_RIGHT not tested.  

**Trajectory Evidence:**  
- H12-1 to H12-3: K3 SPLIT rules confirmed.  
- H12-4: K2 BOTH_LEFT rule confirmed.  
- H12-6: K1 SPLIT rule confirmed.  

**Note:** Always verify branch classification (BOTH_LEFT, SPLIT, BOTH_RIGHT) before applying a rule.
