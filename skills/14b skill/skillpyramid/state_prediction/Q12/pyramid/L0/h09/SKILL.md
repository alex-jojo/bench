---
name: state-prediction-q12-h09
description: |
  Provisional Skill for Instance Q12
---

### Provisional Skill for Instance Q12

**Supported Rules:**

1. **K2 (G):**  
   - When **both G cards are in positions 4-6 (right half)**, press K2 to move the **leftmost G to the front** (position 1).  
   - *Evidence:* Step 1 of trajectory H09: G50 (position 4) moved to front, shifting others right.

2. **K3 (R):**  
   - When **both R cards are in positions 1-3 (left half)**, press K3 to **shift them right by one position** (e.g., positions 1-2 → 2-3).  
   - *Evidence:* Final step of H09: R44 (position 1) and R18 (position 2) shifted to positions 2-3.  
   - When **R cards are split (one in left, one in right)**, press K3 to **swap the rightmost R with the last element** (position 6).  
   - *Evidence:* Step 2 of H09: R18 (position 6) swapped with B19 (position 6 → 5 and 6).  

3. **K1 (B):**  
   - When **B cards are split (one in left, one in right)**, press K1 to **move the leftmost B to the next position** and **move the rightmost B to the end** (position 6).  
   - *Evidence:* Step 3 of H09: B11 (position 2) moved to 3, B19 (position 4) moved to 6.

**Unresolved Cases:**  
- **K3 (R):** No evidence for **both R cards on the right (positions 4-6)**.  
- **K1 (B):** No evidence for **both B cards on the left or right**.  

**Applicability:**  
- Apply the above rules based on the positions of the inspected color’s cards (B, G, R) before each press.  
- **Split** cases (one card in left half, one in right) trigger specific swaps; **BOTH_LEFT** or **BOTH_RIGHT** trigger shifts.  

**Caveats:**  
- These rules are derived from trajectory H09. A single example cannot confirm universal behavior.  
- Unobserved configurations (e.g., K3 with both R on the right) remain untested.
