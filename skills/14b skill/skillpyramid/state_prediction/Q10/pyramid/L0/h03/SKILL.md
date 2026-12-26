---
name: state-prediction-q10-h03
description: |
  Provisional Skill for Instance Q10
---

### Provisional Skill for Instance Q10

**Supported Rules:**

1. **K1 (G - Green):**
   - **BOTH_LEFT** (both G cards in positions 1–3):  
     Move the card at position 6 to position 1, and the card at position 1 to position 2.  
     *(Observed in step 2 of trajectory H03: [B99, G4, G41, R33, B94, R36] → [R36, B99, G4, G41, R33, B94].)*
   - **BOTH_RIGHT** (both G cards in positions 4–6):  
     Swap positions 4 and 6.  
     *(Observed in step 4 of trajectory H03: [R33, R36, B99, G4, G41, B94] → [R33, R36, B99, G41, B94, G4].)*

2. **K2 (B - Blue):**
   - **BOTH_LEFT** (both B cards in positions 1–3):  
     Swap positions 3 and 5.  
     *(Observed in step 1 of trajectory H03: [B99, G4, B94, R33, G41, R36] → [B99, G4, G41, R33, B94, R36].)*

3. **K3 (R - Red):**
   - **SPLIT** (one R card in positions 1–3, the other in 4–6):  
     Move the right R card to position 1 and the left R card to position 2.  
     *(Observed in step 3 of trajectory H03: [R36, B99, G4, G41, R33, B94] → [R33, R36, B99, G4, G41, B94].)*
   - **BOTH_LEFT** (both R cards in positions 1–3):  
     Move the second R card (position 2) to position 1 and the first R card (position 1) to position 6.  
     *(Observed in step 5 of trajectory H03: [R33, R36, B99, G41, B94, G4] → [R36, B99, G41, B94, G4, R33].)*

**Unresolved Cases:**
- **K1 (G)**: No evidence for **SPLIT** (one G card in left, one in right).  
- **K2 (B)**: No evidence for **BOTH_RIGHT** (both B cards in 4–6) or **SPLIT**.  
- **K3 (R)**: No evidence for **BOTH_RIGHT** (both R cards in 4–6).  

**Application:**  
Use the above rules for tested branches. For untested branches, avoid assumptions and treat as unknown.
