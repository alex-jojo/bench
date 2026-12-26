# Queue Rearrangement Prediction for K2 Press in SPLIT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (color G) in a SPLIT configuration, where one G card is in the left half (positions 1-3) and the other in the right half (positions 4-6).

## Possible Strategies
1. Confirm the SPLIT configuration for color G
2. Execute the split-case-right-to-left operation to move the right G card to the left half
3. Predict the resulting queue state based on the rearrangement rules

## Retrieved Lessons
- **split-case-right-to-left**: Moves the right card of the inspected color from the right half to the left half during SPLIT configuration
- **state-prediction-q04-h04**: SPLIT case rearrangement uses the shared skill to relocate the right card to the left half
- **state-prediction-q04-h02**: K2 (G) in SPLIT cases delegates to the shared skill for consistent behavior

## Execution Checklist
1. **Verify SPLIT configuration**: 
   - Left half contains one G card (G45 at position 1)
   - Right half contains one G card (G34 at position 4)
2. **Execute operation**:
   - Move the right G card (G34 at position 4) to the left half
   - Preserve the left G card's position (G45 remains at position 1)
3. **Predict resulting queue**:
   - New positions: [G45, R64, G34, B95, B37, R89]
   - The right card (G34) moves to position 3, pushing B95 to position 4

## Cautions
- Assumes consistent behavior as observed in trajectories
- Requires valid SPLIT case verification
- The left card's position must remain unchanged
- This prediction is specific to the observed configuration and may not generalize to other instances

Current observations and environment feedback always override this skill.