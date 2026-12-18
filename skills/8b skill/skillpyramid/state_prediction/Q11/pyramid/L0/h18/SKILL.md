---
name: state-prediction-q11-h18
description: |
  Skill: Rearrangement Rules for Keys K1, K2, K3
---

```markdown
## Skill: Rearrangement Rules for Keys K1, K2, K3

### Supported Rules
1. **K1 (Red)**:
   - **BOTH_RIGHT**: Moves both cards to the left half.  
     *Example*: In step 4, pressing K1 when R cards were at positions 5 and 6 (right half) moved them to positions 1 and 3 (left half).  
   - **BOTH_LEFT**: Unresolved; no observed effect in the trajectory.

2. **K2 (Green)**:
   - **BOTH_LEFT**: Leaves cards in the left half.  
     *Example*: In step 2, pressing K2 when G cards were at positions 1 and 2 (left half) left them at positions 2 and 3 (still left half).  
   - **BOTH_RIGHT**: Unresolved; no observed effect in the trajectory.

3. **K3 (Blue)**:
   - **BOTH_LEFT**: Moves one card to the right half.  
     *Example*: In step 1, pressing K3 when B cards were at positions 1 and 3 (left half) moved one to position 4 (right half).  
   - **BOTH_RIGHT**: Unresolved; no observed effect in the trajectory.

### Unresolved Cases
- **K1 (BOTH_LEFT)**: No observed action when both R cards are in the left half.  
- **K2 (BOTH_RIGHT)**: No observed action when both G cards are in the right half.  
- **K3 (BOTH_RIGHT)**: No observed action when both B cards are in the right half.  

### Evidence
- **Trajectory H18**: Steps 1–5 show partial patterns but no complete rule application for all cases.  
- **Terminal Reward**: 0 (goal not reached within budget), indicating incomplete strategy.  

### Notes
- Rules are inferred from observed changes, but untested cases remain.  
- The same key and case use consistent rules, but some scenarios (e.g., BOTH_LEFT for K1) lack evidence.  
```
