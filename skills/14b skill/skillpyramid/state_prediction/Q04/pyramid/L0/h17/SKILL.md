---
name: state-prediction-q04-h17
description: |
  Skill for Instance Q04
---

### Skill for Instance Q04

**Supported Rules:**
- **K2 (G) - BOTH_LEFT:** Swap positions 2 and 4.  
  *Evidence from step H17-2: When both G cards were in the left half, pressing K2 swapped cards at positions 2 and 4.*

- **K1 (R) - SPLIT:** Move the left R card to position 6 and the right R card to position 4.  
  *Evidence from step H17-1: When R cards were split (positions 3 and 5), pressing K1 moved them to positions 6 and 4, respectively.*

- **K3 (B) - BOTH_RIGHT:** Move both B cards to the left half (positions 3 and 4) and swap positions 2 and 3, and positions 5 and 6.  
  *Evidence from step H17-3: When both B cards were in the right half (positions 4 and 5), pressing K3 moved them to positions 3 and 4, with additional swaps between positions 2/3 and 5/6.*

**Unresolved Cases:**
- **K3 (B) - SPLIT:** Inconsistent outcomes observed (e.g., step H17-4 and H17-6). The rule for K3 when B cards are split (one in left, one in right) is unclear due to conflicting results. Further data is needed to confirm the exact rearrangement.

**Applicability:**  
Apply the supported rules for K2 (BOTH_LEFT), K1 (SPLIT), and K3 (BOTH_RIGHT) as observed. Avoid assuming a rule for K3 in SPLIT until more evidence is available.  

**Trajectory Citations:**  
- K2 (BOTH_LEFT): H17-2  
- K1 (SPLIT): H17-1  
- K3 (BOTH_RIGHT): H17-3  
- K3 (SPLIT) inconsistencies: H17-4, H17-6
