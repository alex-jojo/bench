---
name: state-prediction-q12-h18
description: |
  Skill: Color-Based Rearrangement via Key Presses
---

### Skill: Color-Based Rearrangement via Key Presses  
**Rule**:  
- **When both cards of the color inspected by the key are in the same half (left or right)**, pressing the key moves them to the opposite half.  
- **When the cards are split (one in each half)**, pressing the key swaps their positions with adjacent cards in the opposite half.  

**Applicability**:  
This rule applies to all keys (K1, K2, K3) as observed in trajectory **H18**. For example:  
- **K1 (B)**: Moved both B cards from the right half (positions 4–6) to the left half (positions 1–3) in step 1.  
- **K3 (R)**: Moved R cards from the left half (positions 1–3) to the right half (positions 4–6) in step 2.  
- **K2 (G)**: Moved G cards from the right half (positions 5–6) to the left half (positions 1–3) in step 3.  

**Unresolved Cases**:  
- **Split cases**: The rule assumes swapping with adjacent cards, but the exact mechanism (e.g., adjacent card positions) is not fully specified.  
- **Edge cases**: If cards are in the middle of the queue (e.g., positions 3 and 4), the rule’s behavior remains untested.  

**Evidence**:  
Trajectory **H18** demonstrates that following this rule achieves the goal within the budget, confirming its validity for the recorded conditions.
