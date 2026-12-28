---
name: state-prediction-q04-h05
description: |
  The skill identifies that pressing K1 (Red) swaps the first and last cards when both Red cards are in the right half (BOTH_RIGHT), while pressing K3 (Blue) moves both Blue cards to positions 3 and 5 under the same condition. For K2 (Green), splitting the Green cards (one in each half) swaps the second and fourth cards. These rules are supported by the trajectory steps, but untested possibilities like other rearrangement patterns for SPLIT or BOTH_LEFT remain unresolved.
---

The skill identifies that pressing K1 (Red) swaps the first and last cards when both Red cards are in the right half (BOTH_RIGHT), while pressing K3 (Blue) moves both Blue cards to positions 3 and 5 under the same condition. For K2 (Green), splitting the Green cards (one in each half) swaps the second and fourth cards. These rules are supported by the trajectory steps, but untested possibilities like other rearrangement patterns for SPLIT or BOTH_LEFT remain unresolved. 

**Rules:**
- **K1 (R) - BOTH_RIGHT**: Swap first and last cards.
- **K3 (B) - BOTH_RIGHT**: Move both cards to positions 3 and 5.
- **K2 (G) - SPLIT**: Swap second and fourth cards.

**Unresolved Cases**:  
- No evidence for BOTH_LEFT or SPLIT rules beyond K2.  
- The effect of K1 on split cases (step 4) is unclear without further data.  

**Trajectory ID**: H05  
**Observations**:  
- K1's BOTH_RIGHT rule swaps first/last cards.  
- K3's BOTH_RIGHT rule moves Blue cards to positions 3/5.  
- K2's SPLIT rule swaps second/fourth cards.  

**Note**: These rules are derived from the provided trajectory but may not generalize without additional evidence.
