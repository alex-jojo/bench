# Color-Specific Position-Based Rearrangement with K3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 with the BOTH_LEFT case, focusing on the rearrangement of green cards based on their initial positions.

## Possible Strategies
1. Identify the two green cards in the current queue.
2. Determine their positions relative to the case boundary (BOTH_LEFT = positions 1–3).
3. Apply the rearrangement rule for BOTH_LEFT: leave the cards unchanged.
4. Verify the predicted queue against the initial state.

## Retrieved Lessons
- **color-specific-position-based-rearrangement-framework**: For BOTH_LEFT, cards are left unchanged.
- **state-prediction-q01-h08**: BOTH_LEFT cases (e.g., K3) leave cards in their original positions.
- **state-prediction-q01-h12**: Swapping is a general rule, but case-specific rules override it for BOTH_LEFT.

## Execution Checklist
- **Identify green cards**: G35 (pos 2) and G19 (pos 3) are both in positions 1–3 → BOTH_LEFT case.
- **Apply rule**: Leave green cards in their current positions.
- **Predict queue**: The queue remains unchanged after pressing K3.

## Cautions
- The same key and case (K3 + BOTH_LEFT) always use the same rearrangement rule (no swapping).
- Action costs apply even if the queue remains unchanged.
- Current observations and environment feedback always override this skill.