# Color-Driven Card Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A general framework for manipulating card queues by applying color-specific rules based on key presses and card position splits.

## Possible Strategies
- Identify the key-color mapping (K1: R, K2: G, K3: B).
- Determine the branch (BOTH_LEFT, BOTH_RIGHT, SPLIT) based on the positions of the two cards of the inspected color.
- Apply the color-specific rearrangement rule for the branch.

## Retrieved Lessons
- **color-driven-card-rearrangement**: General framework for color-specific card repositioning.
- **state-prediction-q04-h05**: K3 (B) in BOTH_RIGHT moves both B cards to positions 3 and 5.

## Execution Checklist
1. **Identify the color** for the key press (K3 → B).
2. **Determine the branch** (BOTH_RIGHT) based on B card positions (5 and 6).
3. **Apply the rule**: Move both B cards to positions 3 and 5.
   - B86 (position 5) → position 3
   - B57 (position 6) → position 5
4. **Update the queue**:
   - Original: [G60, R40, R1, G16, B86, B57]
   - After rearrangement: [G60, R40, B86, G16, B57, R1]

## Cautions
- Rules apply only when the two cards of the inspected color are in the specified branch.
- Unchanged queues still cost one action.
- Verify that the final queue matches the target state (if applicable).