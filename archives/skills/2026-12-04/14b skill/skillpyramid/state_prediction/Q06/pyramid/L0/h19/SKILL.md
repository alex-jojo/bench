---
name: state-prediction-q06-h19
description: |
  Provisional Skill for Instance Q06
---

### Provisional Skill for Instance Q06

**Key Rules Observed:**

- **K1 (G):**  
  When both G cards are *split* (one in positions 1–3, one in 4–6), pressing K1 **swaps the first and third elements of the left half**.  
  *Evidence:* Step 3, trajectory H19. Before: [B53, R26, B51] → After: [B51, B53, R26].

- **K2 (B):**  
  When both B cards are *split*, pressing K2 **rotates the entire queue left by one**.  
  *Evidence:* Steps 1 and 2, trajectory H19.  
  - Step 1: [R17, G5, B53, R26, B51, G4] → [G5, B53, R26, B51, G4, R17].  
  - Step 2: [G5, B53, R26, B51, G4, R17] → [B53, R26, B51, G4, R17, G5].

- **K3 (R):**  
  - When both R cards are in the **right half** (positions 4–6), pressing K3 **rotates the right half left by one**.  
    *Evidence:* Step 6, trajectory H19. Before: [G4, R17, R26] → After: [R17, R26, G4].  
  - When R cards are *split*, pressing K3 **rotates the right half right by one**.  
    *Evidence:* Step 5, trajectory H19. Before: [R26, G4, R17] → After: [G4, R17, R26].  

**Unresolved Cases:**  
- The exact behavior of K3 when R cards are in the *left half* (BOTH_LEFT) is untested.  
- The rule for K3 during split states may require further confirmation, as the observed rotation direction (right/left) depends on the initial split configuration.  

**Applicability:**  
- These rules apply to the observed conditions in trajectory H19.  
- Other configurations (e.g., K3 with BOTH_LEFT, K1 with BOTH_LEFT/RIGHT) are not yet tested.  

**Note:** A single trajectory cannot confirm universal rules, but these observations align with the observed transitions.
