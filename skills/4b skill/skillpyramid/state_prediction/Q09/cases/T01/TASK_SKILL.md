# Color-Based Key Rearrangement for K2 (Blue) with SPLIT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (Blue) with a SPLIT case, ensuring the rearrangement aligns with the observed rules for color-based key presses.

## Possible Strategies
1. **Identify the color for K2**: K2 corresponds to Blue (B).  
2. **Locate both B cards**: Find the positions of the two Blue cards in the current queue.  
3. **Determine the case**: Check if the cards are split (one in left half, one in right).  
4. **Apply the rearrangement rule**: For SPLIT, move the left Blue card to the right half.  
5. **Generate the next state**: Rearrange the queue according to the rule, ensuring six distinct cards.

## Retrieved Lessons
- **K2 (Blue) SPLIT rule**: Move the left Blue card to the right half (as observed in trajectory H11).  
- **Queue integrity**: Ensure the final state maintains six distinct cards.  
- **Position analysis**: Confirm the left and right halves are positions 1–3 and 4–6, respectively.

## Execution Checklist
1. **Color Assignment**: Map K2 to Blue (B).  
2. **Card Localization**:  
   - Current queue: R83 B50 G45 R58 B63 G19.  
   - Blue cards are at positions 2 (B50) and 5 (B63) → SPLIT case.  
3. **Rule Application**:  
   - Move the left Blue card (position 2) to the right half.  
   - Swap positions 2 (B50) and 4 (R58).  
4. **Next State Generation**:  
   - New queue: R83 R58 G45 B50 B63 G19.  
   - Verify all cards are distinct and the B cards are now in the right half.  

## Cautions
- The rule for K2 in SPLIT cases is based on observed trajectories (H11) and may not account for all edge cases.  
- Ensure the final queue maintains six distinct cards.  
- Environmental feedback may override the predicted state if the actual behavior differs.  
- This skill assumes the same rearrangement rule applies for the same key and case.