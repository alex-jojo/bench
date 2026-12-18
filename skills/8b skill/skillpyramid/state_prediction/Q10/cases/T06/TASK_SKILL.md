# Predict Queue After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (R) with a BOTH_RIGHT position case, applying key-specific rearrangement rules.

## Possible Strategies
1. Verify the position case for R cards in the current queue.
2. Apply K3's rearrangement rule for BOTH_RIGHT case.
3. Generate the next_state by reordering the cards according to the rule.

## Retrieved Lessons
- **position-case-detection-and-rearrangement**: Detects card positions and applies key-specific rules for K3 (R) in BOTH_RIGHT cases.
- **state-prediction-q10-h11**: Uses shared logic to apply rearrangement rules for K3 (R) based on detected position cases.

## Execution Checklist
- **Verify BOTH_RIGHT case**: Confirm both R cards (R63 and R84) are in positions 4-6.
- **Apply K3 rule for BOTH_RIGHT**: Move left R (position 4) to position 5, and right R (position 5) to position 6. The card at position 6 (G1) moves to position 4.
- **Generate next_state**: Reorder the queue as [G78, B60, B27, G1, R63, R84].

## Cautions
- Ensure correct identification of BOTH_RIGHT case for R cards.
- Verify rule consistency with inspection_colors (R for K3).
- Account for fixed queue card IDs; no card is removed or added.