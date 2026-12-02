# Predict Queue After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (color R) with position case SPLIT, applying color-specific rearrangement rules.

## Possible Strategies
1. Identify the two R cards in the current queue.  
2. Determine their positions relative to the SPLIT case.  
3. Apply the SPLIT rearrangement rule for K2 (R).  
4. Generate the updated queue state.  

## Retrieved Lessons
- **key-press-color-position-adjustment**: Defines color-specific rearrangement rules for SPLIT case.  
- **state-prediction-q07-h15**: Maps color-position cases to rearrangement logic.  
- **state-prediction-q07-h11**: Ensures key press execution aligns with color and position rules.  

## Execution Checklist
1. **Identify R cards**: Locate both R cards in the current queue.  
   - Current queue: `R88`, `B15`, `G93`, `B23`, `R12`, `G8`.  
   - R cards at positions 1 (R88) and 5 (R12).  

2. **Determine position case**:  
   - R88 (pos1) in first half (1–3), R12 (pos5) in second half (4–6).  
   - Case: **SPLIT**.  

3. **Apply SPLIT rule for K2 (R)**:  
   - Move right card (R12) to first half.  
   - Move left card (R88) to second half.  
   - Swap positions: R12 → pos3, R88 → pos5.  

4. **Generate new queue**:  
   - New queue: `B15`, `G93`, `R12`, `B23`, `R88`, `G8`.  

## Cautions
- Assumes SPLIT case for K2 (R) swaps R cards to ensure one in each half.  
- Environment feedback may override expected behavior.  
- Verify final queue matches color and position rules.  
- If cards are not swapped, recheck position case and rules.  

Current observations and environment feedback always override this skill.