# Predict Split Case Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing a key with a split color configuration by relocating the right card of the inspected color to the left half.

## Possible Strategies
1. Confirm the SPLIT configuration for the inspected color (R for K1)
2. Identify the right card (R10 in position 4) and left card (R25 in position 3)
3. Execute right-to-left card swap maintaining color duality

## Retrieved Lessons
- **split-case-right-to-left**: Move the right card of the inspected color to the left half while preserving the left card's position
- **state-prediction-q04-h12**: SPLIT cases require specialized handling for right card relocation
- **state-prediction-q04-h18**: Position-dependent rearrangement with SPLIT delegation

## Execution Checklist
1. **Verify SPLIT case**: Confirm one R card in left half (position 3) and one in right half (position 4)
2. **Identify cards**: Left card = R25 (position 3), Right card = R10 (position 4)
3. **Execute rearrangement**: 
   - Move right card (R10) from position 4 to position 2
   - Preserve left card (R25) in position 3
4. **Adjust queue**: 
   - New positions: [G77, R10, R25, G73, B75, B38]
   - Verify R cards are now both in left half (positions 2-3)

## Cautions
- Assumes consistent behavior across keys and colors as observed in trajectories
- Verify color positions before execution
- This prediction is specific to the observed trajectory and may not generalize to all scenarios

Current observations and environment feedback always override this skill.