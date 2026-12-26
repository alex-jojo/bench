---
name: state-prediction-q10-h03
description: |
  Provisional Skill:
---

### Provisional Skill:  
**Key Press Behavior**  
When pressing a key, the two cards of the inspected color are swapped based on their positions:  
- **BOTH_LEFT**: The second card moves to the right (e.g., B99 and B94 in the initial queue).  
- **BOTH_RIGHT**: The first card moves to the left (e.g., G41 and G4 in step 4).  
- **SPLIT**: The cards are swapped (e.g., R33 and R36 in step 3).  

**Supported Rules**:  
- **Color-Specific Swaps**: Each key press swaps the two cards of its inspected color, with movement direction determined by their positions.  
- **Position-Driven Rearrangement**: Cards in the same half (left/right) are shifted to the opposite half; split cards are directly swapped.  

**Unresolved Cases**:  
- **Non-Adjacent Cards in Same Half**: If the two cards are in the same half but not adjacent, the movement rules (e.g., second card moving right) may not apply consistently.  
- **Overlapping Positions**: If swapping results in cards occupying the same position, the exact behavior is not observed in the trajectory.  

**Evidence**:  
- **Step 1 (K2/B)**: B99 (left) and B94 (left) → B94 moves to the right (position 5).  
- **Step 2 (K1/G)**: G4 (left) and G41 (left) → G41 moves to the right (position 4).  
- **Step 3 (K3/R)**: R33 (left) and R36 (right) → swapped to positions 2 and 1.  
- **Step 4 (K1/G)**: G4 (right) and G41 (right) → G4 moves to the left (position 3).  
- **Step 5 (K3/R)**: R33 (left) and R36 (left) → swapped to positions 2 and 1.  

**Untested Possibility**:  
The rule that cards in the same half are always shifted to the opposite half (e.g., left → right or right → left) may not apply if the cards are not directly adjacent or if the queue size changes.  

**Conclusion**:  
The key press behavior is consistent with swapping cards of the inspected color based on their positions, with direction determined by half placement. Unresolved cases involve non-adjacent cards or overlapping positions.
