# Predict Queue After K1 Press with Split Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To predict the queue state after pressing K1 (R) with a SPLIT case, ensuring R cards are swapped across halves while maintaining other cards in original order.

## Possible Strategies
1. Identify both R cards in the current queue.  
2. Confirm they are in a SPLIT case (one in left half, one in right half).  
3. Swap their positions across halves.  
4. Output the resulting queue.  

## Retrieved Lessons
- **Color-Driven Card Rearrangement**: Swap R cards when in SPLIT case (one in left, one in right).  
- **Key Press Effects**: Swapping occurs regardless of other cards, preserving their order.  
- **Split Case Handling**: R cards are swapped across halves, with left card moving to right and right card moving to left.  

## Execution Checklist
1. **Identify R cards**: Check positions 1–6 for two R cards.  
   - Current queue: R36 (pos 1), G96 (pos 2), B30 (pos 3), G46 (pos 4), B70 (pos 5), R42 (pos 6).  
   - R cards at positions 1 (left) and 6 (right) → SPLIT case.  

2. **Swap R cards**:  
   - Move R36 (pos 1) to right half (pos 6).  
   - Move R42 (pos 6) to left half (pos 1).  

3. **Verify other cards**: Ensure non-R cards remain in original order.  

4. **Output predicted queue**:  
   - New queue: R42 (pos 1), G96 (pos 2), B30 (pos 3), G46 (pos 4), B70 (pos 5), R36 (pos 6).  

## Cautions
- Assumes consistent split case behavior (R cards swap across halves).  
- If environmental feedback contradicts expected swaps, adjust rules.  
- Pressing K1 costs one action even if the queue remains unchanged.  

Current observations and environment feedback always override this skill.