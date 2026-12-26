# Predict Queue After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 with a SPLIT case and inspecting color R, based on color-driven rearrangement rules.

## Possible Strategies
1. Identify the two R cards in the current queue.  
2. Determine their positions relative to the SPLIT case (one in left half, one in right half).  
3. Apply the SPLIT rearrangement rule for K3: move the left R card to the right half.  
4. Generate the predicted queue state after the press.

## Retrieved Lessons
- **Color-Driven Rearrangement (state-prediction-q10-h14):** When pressing K3 (R) with a SPLIT case, the left R card is moved to the right half.  
- **Case-Based Positioning (state-prediction-q10-h16):** For SPLIT cases, the left card of the split pair is moved to the right half.  
- **Queue Prediction (state-prediction-q10-h04):** The press action rearranges the queue based on the key's color and case, with the SPLIT rule applying consistently.

## Execution Checklist
1. **Locate R cards**: Check the current queue for both R cards.  
   - Current queue: B15, R82, B80, G85, R7, G27.  
   - R cards are at positions 2 (R82) and 5 (R7).  

2. **Determine case**:  
   - Position 2 (left half) and 5 (right half) → SPLIT case.  

3. **Apply SPLIT rule**:  
   - Move the left R (position 2) to the right half.  
   - Swap R82 (position 2) with R7 (position 5).  

4. **Generate predicted queue**:  
   - After swapping, the queue becomes: B15, R7, B80, G85, R82, G27.  

## Cautions
- Assumes the SPLIT rule applies consistently for K3.  
- If the environment’s rules change, the predicted outcome may differ.  
- The action costs one step regardless of whether the queue changes.  

Current observations and environment feedback always override this skill.