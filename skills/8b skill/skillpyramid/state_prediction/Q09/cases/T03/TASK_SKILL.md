# Predict Queue After K3 Press with Split G Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (Green) when the color case is SPLIT, applying color-specific movement rules derived from observed patterns.

## Possible Strategies
1. Identify the positions of both G cards in the current queue.
2. Apply the SPLIT rule for K3 (G): move the right G card to position 3, shifting the card originally at position 3 to the end of the queue.
3. Verify the rearrangement matches the observed pattern from trajectory examples.

## Retrieved Lessons
- **K3 (G) SPLIT Rule**: Move the right G card to position 3, shifting the card at position 3 to the end of the queue (as observed in trajectory H20).
- **Position-Based Rearrangement**: Always apply the same rule for K3 and SPLIT case, ensuring consistency with prior examples.

## Execution Checklist
1. **Identify G Card Positions**:  
   - Current queue: [R35, R41, G91, G95, B45, B89]  
   - G91 (position 3), G95 (position 4) → SPLIT case detected.

2. **Apply K3 (G) SPLIT Rule**:  
   - Move G95 (right G at position 4) to position 3.  
   - Shift the card at position 3 (G91) to the end of the queue (position 6).  

3. **Compute New Queue**:  
   - New positions:  
     - Position 1: R35  
     - Position 2: R41  
     - Position 3: G95 (from position 4)  
     - Position 4: B45 (original position 5)  
     - Position 5: B89 (original position 6)  
     - Position 6: G91 (from position 3)  

## Cautions
- Ensure the rule applies consistently for K3 and SPLIT case, as observed in trajectory examples.  
- Verify the movement does not conflict with other card positions.  
- Actions that leave the queue unchanged still cost an action, but this case involves a valid rearrangement.  

Current observations and environment feedback always override this skill.