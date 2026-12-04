# Queue Prediction for K2 Press with G Cards in BOTH_RIGHT

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 when the inspected color (G) cards are in the BOTH_RIGHT configuration (positions 4–6).

## Possible Strategies
Apply the K2-specific rearrangement rule for G cards in the right half. Based on observed patterns in similar scenarios, the rule likely involves swapping or reordering the G cards in the right half, potentially moving one to the front.

## Retrieved Lessons
- **color-based-card-rearrangement-logic**: Provides a schema for conditional swaps based on color distribution and position halves.
- **conditional-color-based-card-rearrangement-strategy**: Offers a framework for selecting rules based on color and configuration.
- **state-prediction-q02-h04**: Observed that pressing K2 on G cards in the right half (positions 4–5) resulted in swapping their positions.
- **state-prediction-q02-h03**: Suggests that K2 may move the second G card to the end when in the left half, but this is not directly applicable to the right half.

## Execution Checklist
1. **Identify G Cards**: Confirm the positions of both G cards in the queue. In the current observation, they are at positions 5 (G14) and 6 (G62).
2. **Validate Configuration**: Ensure the G cards are in the right half (positions 4–6), which they are (positions 5 and 6).
3. **Apply K2 Rule**: Based on the observed pattern from state-prediction-q02-h04, pressing K2 swaps the G cards in the right half. This results in G62 moving to position 5 and G14 moving to position 6.

## Cautions
- The exact rule for K2/BOTH_RIGHT is not explicitly defined in the retrieved skills. The prediction assumes a swap based on partial evidence.
- If the rule differs (e.g., moving one G card to the front), the prediction may be incorrect.
- Always verify against environment feedback if available.

Current observations and environment feedback always override this skill.