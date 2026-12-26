---
name: state-prediction-q08-h19
description: |
  Skill for Instance Q08
---

### Skill for Instance Q08

**Supported Rules:**
- **K2 (R) - BOTH_LEFT:** Swaps positions 1 ↔ 3 and 2 ↔ 4.  
  *Observed in step 1 of trajectory H19: [R33, B55, R20, B70, G15, G78] → [B70, R33, B55, R20, G15, G78].*
- **K3 (B) - BOTH_LEFT:** Swaps positions 2 ↔ 6.  
  *Observed in step 2 of trajectory H19: [B70, R33, B55, R20, G15, G78] → [B70, G78, B55, R20, G15, R33].*
- **K2 (R) - BOTH_RIGHT:** Swaps positions 3 ↔ 5.  
  *Observed in step 3 of trajectory H19: [B70, G78, B55, R20, G15, R33] → [B70, G78, G15, R20, B55, R33].*
- **K1 (G) - BOTH_LEFT:** Rotates positions 3–6 left by one.  
  *Observed in step 4 of trajectory H19: [B70, G78, G15, R20, B55, R33] → [B70, G78, R20, B55, R33, G15].*

**Unresolved Cases:**  
- No observations for K1 (G) with SPLIT or BOTH_RIGHT.  
- No observations for K3 (B) with SPLIT or BOTH_RIGHT.  
- No observations for K2 (R) with SPLIT.  

**Applicability:**  
These rules apply only to the observed branches (BOTH_LEFT, BOTH_RIGHT) in trajectory H19. Other cases require further testing.
