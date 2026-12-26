# Key-Color Queue Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Card-rearrangement prediction for queue transformations triggered by key presses (K1, K2, K3) based on inspected color distribution and positional configuration.

## Possible Strategies
1. Identify the inspected color via the pressed key (K1→R, K2→G, K3→B)
2. Locate both cards of the inspected color in the queue
3. Determine positional case (BOTH_LEFT, BOTH_RIGHT, SPLIT)
4. Apply key-specific rearrangement rule for the identified case

## Retrieved Lessons
- **key-color-positional-rearrangement-schema**: Provides general framework for conditional logic governing key-activated transformations based on color distribution and configuration.
- **state-prediction-q04-h05**: Confirms that for K2 (G) with SPLIT configuration, the right green card moves to position 1.
- **state-prediction-q04-h02**: Shows K2 behavior with right-half green cards, though not directly applicable to SPLIT cases.

## Execution Checklist
1. Confirm inspected color for K2 is G (green)
2. Identify green cards in current queue: G50 (position 3), G85 (position 4)
3. Verify SPLIT configuration (one green in left half, one in right half)
4. Apply rule from state-prediction-q04-h05: Move right green card (G85 at position 4) to position 1
5. Shift other cards rightward to accommodate the move

## Cautions
- Only applies to SPLIT configuration for K2/G; rules for other configurations (BOTH_LEFT, BOTH_RIGHT) are unconfirmed
- Assumes consistent behavior for K2/G SPLIT as observed in state-prediction-q04-h05
- No evidence for interactions with other keys or untested configurations

Current observations and environment feedback always override this skill.