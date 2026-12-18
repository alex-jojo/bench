# Predict Queue After K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 (G) when both G cards are in the left half (BOTH_LEFT case).

## Possible Strategies
1. Confirm G card positions (1-3) for BOTH_LEFT case
2. Apply K1-specific rearrangement rule for BOTH_LEFT
3. Generate next_state by reordering cards according to the rule

## Retrieved Lessons
- **position-case-detection-and-rearrangement**: 
  - K1 (G) BOTH_LEFT: Move left G to position 6, right G to position 2
- **state-prediction-q10-h07**: 
  - Shared logic for K1/G rearrangement with consistent case detection
- **state-prediction-q10-h11**: 
  - Position-case detection for K1/G with rule-based transformations

## Execution Checklist
1. **Verify Position Case**: Confirm both G cards (G40 and G43) are in positions 1-3 (current queue: [G40, R24, G43, R19, B17, B70])
2. **Apply K1 Rule for BOTH_LEFT**:
   - Move left G (position 1: G40) to position 6
   - Move right G (position 3: G43) to position 2
3. **Reorder Queue**:
   - Position 1: Original position 2 (R24)
   - Position 2: Original position 3 (G43)
   - Position 3: Original position 4 (R19)
   - Position 4: Original position 5 (B17)
   - Position 5: Original position 6 (B70)
   - Position 6: Original position 1 (G40)
4. **Output Result**: [R24, G43, R19, B17, B70, G40]

## Cautions
- Assumes rule table is available for K1/BOTH_LEFT
- Requires exact position mapping (positions 1-3 for BOTH_LEFT)
- No action_space commands needed for prediction
Current observations and environment feedback always override this skill.