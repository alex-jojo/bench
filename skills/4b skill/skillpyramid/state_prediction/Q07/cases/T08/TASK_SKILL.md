# Predict Queue After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (color G) with position case BOTH_RIGHT, applying color-specific rearrangement rules.

## Possible Strategies
1. Identify both G cards in the current queue.  
2. Confirm their positions (BOTH_RIGHT: positions 4–6).  
3. Apply the color-specific rule for K3 (G) in BOTH_RIGHT case: swap cards to positions 5 and 6.  
4. Generate the updated queue state.  

## Retrieved Lessons
- **key-press-color-position-adjustment**: Rearranges cards based on color and position case (BOTH_RIGHT for G swaps to positions 5 and 6).  
- **state-prediction-q07-h11**: Ensures consistency in case-based rearrangement for K3.  

## Execution Checklist
1. **Identify G cards**: Check the current queue for two cards with color G.  
   - Current queue: R41 B97 R29 G85 B98 G19 → G85 (pos 4), G19 (pos 6).  
2. **Verify position case**: Confirm both G cards are in positions 4–6 (BOTH_RIGHT).  
3. **Apply rearrangement rule**:  
   - For K3 (G) and BOTH_RIGHT: Swap G85 (pos 4) and G19 (pos 6) to positions 5 and 6.  
4. **Generate predicted queue**:  
   - New queue: R41 B97 R29 B98 G85 G19.  

## Cautions
- Exact rearrangement logic depends on the color-specific rules in `key-press-color-position-adjustment`.  
- Ensure the position case (BOTH_RIGHT) matches the actual card positions before applying rules.  
- If the queue remains unchanged, the action still costs one budget.  
- Current observations and environment feedback always override this skill.