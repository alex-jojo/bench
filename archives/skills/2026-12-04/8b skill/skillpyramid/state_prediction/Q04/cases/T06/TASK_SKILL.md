# Predict Queue After K2 Press (BOTH_RIGHT)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K2 (G) when both G cards are in the right half (positions 4-6).

## Possible Strategies
1. Confirm the inspected color (G) is in a BOTH_RIGHT configuration.
2. Apply the specific rearrangement rule for K2 in BOTH_RIGHT cases.

## Retrieved Lessons
- **state-prediction-q04-h02**: When K2 (G) is pressed in BOTH_RIGHT, the right G card (position 6) moves to position 1, and the left G card (position 5) remains in position 5. This rule applies directly to the current scenario.

## Execution Checklist
1. **Verify Position Case**: Confirm G cards are in positions 5 and 6 (BOTH_RIGHT).  
   - Current queue: [B85, R37, B13, R94, G63, G62] → G63 (pos 5), G62 (pos 6).  
2. **Execute Rearrangement**:  
   - Move right G (G62 in pos 6) to position 1.  
   - Left G (G63 in pos 5) remains in position 5.  
3. **Adjust Queue**:  
   - Shift cards to accommodate the new positions.  
   - Resulting queue: [G62, B85, R37, B13, G63, R94].

## Cautions
- Assumes the position case is correctly identified as BOTH_RIGHT.  
- No action_space commands are available for execution; this is a prediction-based skill.  
- The rule is derived from observed behavior in trajectory H02 and may not generalize to other instances.