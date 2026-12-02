# Color-Specific Split Rearrangement for K3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (green) with a SPLIT case by swapping the two green cards between the halves of the queue.

## Possible Strategies
1. Identify the two green cards in the current queue.
2. Determine their positions to confirm the SPLIT case (one in each half).
3. Swap the green cards between the halves based on the SPLIT rule.
4. Output the rearranged queue.

## Retrieved Lessons
- **color-specific-position-based-rearrangement-framework**: Confirms that SPLIT cases require swapping cards between halves.
- **state-prediction-q01-h12**: States that pressing a key swaps the two cards of the assigned color regardless of their initial positions.
- **state-prediction-q01-h06**: Validates that key presses universally swap color pairs, even when split.

## Execution Checklist
- **Identify green cards**: Locate G18 (pos3) and G56 (pos5) in the initial queue.
- **Confirm SPLIT case**: One green card in positions 1–3 (G18), one in 4–6 (G56).
- **Swap cards between halves**: Move G18 to position 5 and G56 to position 3.
- **Verify rearrangement**: Ensure the new queue reflects the swapped green cards.

## Cautions
- The action costs one budget even if the queue remains unchanged (though it does change here).
- Ensure the same key (K3) and case (SPLIT) consistently apply the swap rule.
- Cross-verify with trajectory examples (e.g., H12, H08) for consistency in split cases.

Current observations and environment feedback always override this skill.