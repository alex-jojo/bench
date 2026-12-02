---
name: state-prediction-q02-h09
description: |
  Skill Output
---

### Skill Output

**Provisional Skill:**  
When a key is pressed, the two cards of the inspected color are rearranged based on the case:  
- **BOTH_LEFT**: Move both cards to the left half (positions 1–3).  
- **BOTH_RIGHT**: Move both cards to the right half (positions 4–6).  
- **SPLIT**: Move one card to the left half and one to the right half (swapping their positions to ensure one is in each half).  

**Supported Rules:**  
1. **BOTH_LEFT**: Pressing K1 (B) with both cards in the left half leaves them in the left half (e.g., step 4).  
2. **BOTH_RIGHT**: Pressing K3 (R) with both cards in the right half keeps them in the right half (e.g., step 3).  
3. **SPLIT**: Pressing K2 (G) or K3 (R) with cards split between halves moves them to the right half (e.g., step 1 for G, step 3 for R). Pressing K1 (B) with split moves them to the left half (e.g., step 2).  

**Unresolved Cases:**  
- The rule for **SPLIT** appears inconsistent: K1 (B) moves cards to the left, while K2 (G) and K3 (R) move them to the right. This contradicts the problem's assertion that the same key and case use the same rule.  
- The **BOTH_LEFT** rule for K1 (B) in step 4 does not alter the queue, but other cards are rearranged, suggesting the action may involve swapping cards beyond the inspected pair.  

**Evidence from Trajectory H09:**  
- Step 1 (K2, G, SPLIT): G cards move to right half.  
- Step 2 (K1, B, SPLIT): B cards move to left half.  
- Step 3 (K3, R, SPLIT): R cards move to right half.  
- Step 4 (K1, B, BOTH_LEFT): B cards remain in left half.  

**Untested Possibility:**  
The **SPLIT** rule for K1 (B) may involve moving the right card to the left half and the left card to the right half, but this is not consistently observed across all cases.  

**Alternative Explanation:**  
The observed rearrangements may involve swapping the two inspected cards to ensure one is in each half, but the exact mechanics depend on the key's color and case. This remains unconfirmed due to inconsistencies in the trajectory.
