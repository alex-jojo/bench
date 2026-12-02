# Color-Driven Rearrangement Based on Key and Card Positions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 (color G) with a split case, applying the color-based rearrangement rules for split positions.

## Possible Strategies
1. Identify the two G cards in the current queue.  
2. Determine the case (split) based on their positions.  
3. Apply the split rule for K1 (G): swap the first G card with the first element and the second G card with the fifth element.  
4. Predict the resulting queue state after the key press.

## Retrieved Lessons
- **K1 (G) - SPLIT**: When G cards are split (one in each half), the first G card swaps with the first element, and the second G card swaps with the fifth element (as observed in trajectory H17).  
- **Key press cost**: Even if the queue remains unchanged, the action still costs one action.  
- **Case consistency**: The same key and case always use the same rearrangement rule.  

## Execution Checklist
1. **Identify G cards**: Locate both G cards in the current queue.  
   - Current queue: B21, B57, G95, R40, G67, R69.  
   - G cards are at positions 3 (G95) and 5 (G67).  

2. **Determine case**:  
   - One G card in positions 1–3 (position 3), one in positions 4–6 (position 5).  
   - Case: **SPLIT**.  

3. **Apply split rule for K1 (G)**:  
   - Swap the first G card (position 3) with the first element (B21).  
   - Swap the second G card (position 5) with the fifth element (R40).  

4. **Predict new queue**:  
   - After swapping: G95 (position 1), B57 (position 2), B21 (position 3), R40 (position 4), G67 (position 5), R69 (position 6).  

## Cautions
- The split rule for K1 (G) assumes the G cards are swapped with the first and fifth elements.  
- The key press costs one action even if the queue remains unchanged.  
- The same key and case must use the same rearrangement rule.  
- The predicted queue is based on the observed rules from trajectory H17 and may vary if untested scenarios arise.  

Current observations and environment feedback always override this skill.