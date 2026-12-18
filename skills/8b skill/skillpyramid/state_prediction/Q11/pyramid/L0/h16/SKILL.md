---
name: state-prediction-q11-h16
description: |
  Skill: Rearrangement Rules for K1, K2, K3
---

```markdown
## Skill: Rearrangement Rules for K1, K2, K3

### Supported Rules
- **K2 (G)**:  
  - **BOTH_RIGHT**: Move both G cards to the first half by swapping with the first two cards of the first half.  
    *Example*: In step 2, G23 (pos 4) and G43 (pos 6) swapped with R21 (pos 1) and B4 (pos 2), resulting in G23 at pos 3 and G43 at pos 5.  
  - **SPLIT**: Swap non-G cards in the second half (positions 4-6).  
    *Example*: In step 3, R90 (pos 4) and R21 (pos 6) swapped, moving R21 to pos 4 and R90 to pos 6.  

- **K3 (B)**:  
  - **BOTH_LEFT**: Move the first B card to the end of the second half.  
    *Example*: In step 4, B4 (pos 1) moved to pos 4, while B18 (pos 2) remained.  
  - **BOTH_RIGHT**: Move both B cards to the first half by swapping with the first two cards of the first half.  
    *Example*: In step 1, B4 (pos 2) and B18 (pos 3) swapped with R21 (pos 4) and R90 (pos 5), resulting in B4 at pos 2 and B18 at pos 3.  

### Unresolved Cases
- **K1 (R)**: No observed actions for R, so rules cannot be inferred.  
- **K3 (B) in SPLIT**: No recorded steps for B in SPLIT case.  

### Observations
- **K2 (G)**: Steps 2 and 3 demonstrate clear patterns for BOTH_RIGHT and SPLIT.  
- **K3 (B)**: Steps 1 and 4 show consistent movement of B cards between halves.  
- **Terminal Reward**: The goal was not achieved (reward 0), but steps may still contain valid rearrangements.  

### Notes
- Rules apply only to the observed cases. Untested scenarios (e.g., K3 in SPLIT) require further data.  
- The same key and case always use the same rearrangement rule within this instance.  
```
