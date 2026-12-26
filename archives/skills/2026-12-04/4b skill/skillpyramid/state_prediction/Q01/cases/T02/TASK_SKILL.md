# Color-Specific Split Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 with a SPLIT case, focusing on swapping the two blue cards across the queue's halves.

## Possible Strategies
1. Identify the two blue cards in the current queue.
2. Confirm their positions match the SPLIT case (one in each half).
3. Swap the blue cards between the halves.
4. Verify the resulting queue state.

## Retrieved Lessons
- **color-specific-position-based-rearrangement**: Case-based swapping (SPLIT → swap across halves).
- **state-prediction-q01-h08**: SPLIT case requires swapping cards between halves.
- **state-prediction-q01-h12**: Key press swaps color pairs regardless of position, but SPLIT case overrides this with halved swapping.

## Execution Checklist
1. **Identify target color**: K2 corresponds to blue (B).
2. **Locate both B cards**: Check the current queue for two B cards.
3. **Verify SPLIT case**: Confirm one B card is in positions 1–3 (front half), and the other in positions 4–6 (back half).
4. **Swap cards**: Exchange the positions of the two B cards (front → back, back → front).
5. **Confirm rearrangement**: Ensure the new queue reflects the swapped B cards.

## Cautions
- Case-specific rules (SPLIT → swap across halves) override general swap logic.
- Ensure the target color's cards are indeed split across halves before applying the swap.
- The same key and case (SPLIT) must use the same rearrangement rule consistently.
- If the B cards are not split, the swap rule does not apply, and the queue remains unchanged.

Current observations and environment feedback always override this skill.