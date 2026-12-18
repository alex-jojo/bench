---
name: state-prediction-q03-h11
description: |
  Skill: Rearrangement Rules for Keys in Instance Q03
---

```markdown
## Skill: Rearrangement Rules for Keys in Instance Q03

### Supported Rules
1. **K1 (G)**:  
   - **Case: SPLIT** (cards in positions 2 and 4)  
     - **Action**: Reverse the first three positions of the queue.  
     - *Evidence*: Steps 1 and 3 show K1 swaps positions 1-3 (e.g., `R12, G96, R35` → `R35, G96, R12`).  

2. **K3 (B)**:  
   - **Case: BOTH_RIGHT** (cards in positions 5 and 6)  
     - **Action**: Swap positions 2 and 4 (G cards).  
     - *Evidence*: Step 2 swaps `G96` (position 2) and `G95` (position 4) when B cards are in the right half.  

### Unresolved Cases
- **K2 (R)**:  
  - **Case: SPLIT** (cards in positions 2/4 or 3/4):  
    - *Possibility 1*: Reverse first three positions (as in step 4).  
    - *Possibility 2*: Swap positions 3 and 4 (as in step 5).  
    - *Evidence*: Inconsistent behavior requires further testing.  

- **K3 (B)**:  
  - **Case: SPLIT** (cards in positions 1/5):  
    - *Possibility*: Move B cards to the right half (e.g., step 6).  
    - *Evidence*: No clear rule yet; depends on specific positions.  

### Notes
- **Applicability**: Rules apply only when the specified color and case match.  
- **Unresolved**: K2 and K3 rules for split cases require additional data.  
- **Terminal Goal**: Achieved via K3 in step 7, rearranging B cards to positions 4 and 6.  
```
