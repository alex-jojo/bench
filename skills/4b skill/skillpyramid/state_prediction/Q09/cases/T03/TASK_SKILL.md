# Color-Based Key Rearrangement for G Split

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 with color G in SPLIT case by swapping the two G cards in opposite halves.

## Possible Strategies
1. Identify the positions of the two G cards in the current queue.
2. Confirm the SPLIT case (one G card in each half).
3. Swap the G cards in positions 3 and 4 to align with the observed rule for K3 in SPLIT scenarios.

## Retrieved Lessons
- **color-based-key-rearrangement-framework**: Abstracts the logic of color-driven key press actions, ensuring consistency in how color, position, and action interact.
- **color-based-key-rearrangement-strategy**: Maps key colors to specific rearrangement rules based on card positions.
- **state-prediction-q09-h11**: Specifies that for K3 (G) in SPLIT, the left G card is moved to the right half.
- **state-prediction-q09-h15**: Confirms that K3 in SPLIT swaps the two G cards to positions 3 and 4.

## Execution Checklist
1. **Locate G Cards**: Check the current queue for the two G cards (G91 and G95 in the provided example).
2. **Confirm SPLIT Case**: Verify one G card is in the left half (positions 1–3) and the other in the right half (positions 4–6).
3. **Swap G Cards**: Rearrange the queue so the G card in position 3 moves to position 4, and the G card in position 4 moves to position 3.

## Cautions
- Assumes the G cards are split (one in each half). If not, the rule may not apply.
- The exact mechanics of swapping depend on observed trajectories and may vary in untested scenarios.
- Current observations and environment feedback always override this skill.