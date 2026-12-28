# Color-Based Key Rearrangement for K3 (G) with BOTH_LEFT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (color G) with case BOTH_LEFT, moving the second G card to the end of the queue.

## Possible Strategies
1. Identify the target color (G) for K3.
2. Locate both G cards in the current queue.
3. Confirm they are in the left half (positions 1–3).
4. Apply the rule: move the second G card to the end of the queue.
5. Generate the next state queue.

## Retrieved Lessons
- **color-based-key-rearrangement-framework**: Provides the structural logic for color-based key presses.
- **state-prediction-q09-h15**: Specifies that for K3 in BOTH_LEFT, the second G card is moved to the end.
- **state-prediction-q09-h09**: Confirms the rule for SPLIT cases, which aligns with the logic for BOTH_LEFT.

## Execution Checklist
- **Identify target color**: K3 → G.
- **Locate G cards**: Positions 1 (G25) and 2 (G11).
- **Confirm case**: BOTH_LEFT (both in positions 1–3).
- **Apply rule**: Move the second G card (position 2) to the end.
- **Generate next state**: [G25, R75, B98, B85, R38, G11].

## Cautions
- Rearrangement rules depend on the specific case (BOTH_LEFT, BOTH_RIGHT, or SPLIT).
- A press that leaves the queue unchanged still costs one action.
- The rule for BOTH_LEFT is inferred from the h15 trajectory but may vary in other scenarios.

Current observations and environment feedback always override this skill.