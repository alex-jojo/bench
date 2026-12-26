# Key-Color Position-Based Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing a key with a specific color and position case (BOTH_LEFT, BOTH_RIGHT, or SPLIT).

## Possible Strategies
1. Identify the color associated with the pressed key (K1/B, K2/G, K3/R).
2. Locate both instances of that color in the queue.
3. Determine their positions to apply the case-specific rearrangement rule.
4. Apply the rule to predict the resulting queue state.

## Retrieved Lessons
- **Key-Color Position-Based Rearrangement**: Rearranges two cards of the inspected color based on their positions in the queue when a key is pressed.
- **State-Prediction-Q02-H03**: For BOTH_RIGHT, move the two cards to the right half (positions 4–6).
- **State-Prediction-Q02-H19**: For K3 (R) with both cards in the right half, swap the first R card with the first element.

## Execution Checklist
1. **Identify the color**: K3 corresponds to R.
2. **Locate R cards**: Positions 4 (R58) and 6 (R25).
3. **Determine case**: Both in positions 4–6 → BOTH_RIGHT.
4. **Apply rule**: Move both R cards to the right half. Since they are already in the right half, no change is needed.

## Cautions
- Assumes the case-specific rearrangement rule is consistent across presses.
- Does not account for dynamic changes in card positions outside the specified case.
- Conflicting rules in retrieved skills may require further analysis to resolve discrepancies.