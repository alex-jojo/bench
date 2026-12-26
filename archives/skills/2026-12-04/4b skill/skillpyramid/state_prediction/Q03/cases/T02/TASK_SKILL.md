# Predict K3 Press with B Color and BOTH_RIGHT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (color B) with case BOTH_RIGHT, based on color-specific card rearrangement rules.

## Possible Strategies
1. Identify the two B cards in the current queue.
2. Verify that both B cards are in the right half (positions 4–6) for the BOTH_RIGHT case.
3. Apply the color-specific rearrangement rule for K3 (B) in BOTH_RIGHT: swap the B cards with the cards in the left half (positions 1–2).

## Retrieved Lessons
- **color-based-card-rearrangement**: Defines color-driven swaps based on key presses and positional rules.
- **state-prediction-q03-h03**: Specifies that pressing K3 (B) in BOTH_RIGHT swaps B cards with left-half cards.

## Execution Checklist
- **Locate B cards**: Identify positions of B79 (position 5) and B78 (position 6).
- **Verify case**: Both B cards are in the right half (positions 4–6).
- **Apply rule**: Swap B79 (position 5) with G15 (position 1), and B78 (position 6) with R45 (position 2).

## Cautions
- Assumes consistent rearrangement rules for same key/case combinations.
- May vary with state changes or untested edge cases.
- The same key and case always use the same rearrangement logic.

Current observations and environment feedback always override this skill.