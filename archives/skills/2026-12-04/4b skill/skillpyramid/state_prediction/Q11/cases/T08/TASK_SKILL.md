# Predict Queue After K1 Press with Split Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To predict the queue state after pressing K1 (R) with a SPLIT case, ensuring the two R cards are rearranged between halves based on their positions.

## Possible Strategies
1. Identify the two R cards in the current queue.
2. Determine their positions (left or right half).
3. Apply the SPLIT case rule: swap the R cards between halves.
4. Output the modified queue.

## Retrieved Lessons
- **color-driven-card-rearrangement-based-on-color-and-position**: Use color identification and case-based swaps for R cards.
- **state-prediction-q11-h10**: Key press effects with color and position constraints (SPLIT case swaps cards between halves).

## Execution Checklist
1. **Locate R cards**: Check the current queue for R cards. In the initial state, R15 is in position 3 (left), R29 in position 6 (right).
2. **Confirm SPLIT case**: One R card in left half (positions 1–3), one in right half (positions 4–6).
3. **Apply SPLIT rule**: Swap R cards between halves. R15 moves to the right half, R29 moves to the left half.
4. **Output new queue**: Rearrange the queue so R15 is in the right half and R29 in the left half.

## Cautions
- Ensure the case (SPLIT) is correctly applied.
- Verify that the action counts as a press even if the queue remains unchanged.
- If the queue remains unchanged after pressing, the action still costs one step.

Current observations and environment feedback always override this skill.