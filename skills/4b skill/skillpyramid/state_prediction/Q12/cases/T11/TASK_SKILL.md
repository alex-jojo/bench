# Predict K2 (Green) with BOTH_RIGHT Rearrangement

This skill predicts the queue state after pressing K2 (Green) with the BOTH_RIGHT case, applying the observed rearrangement rules for Green cards in the right half of the queue.

## Purpose
Predict the queue state after a K2 press when both Green cards are in the right half (positions 4–6), following the observed rule of swapping the first Green card with the first position.

## Possible Strategies
1. Identify the target color (Green) for K2.
2. Confirm both Green cards are in the right half (positions 4–6).
3. Apply the rule: Swap the first Green card (position 4) with the first position (1), leaving the second Green card (position 6) unchanged.

## Retrieved Lessons
- **K2 (G) with BOTH_RIGHT**: Swap the first Green card with the first position (e.g., G at 4 → 1, G at 6 → 6). Observed in trajectory H20 and H07.
- **Consistency in rules**: The rule applies when both Green cards are in the right half, as per state-prediction-q12-h20 and state-prediction-q12-h07.

## Execution Checklist
- **Check target color**: Confirm K2 corresponds to Green.
- **Check card positions**: Ensure both Green cards are in positions 4–6.
- **Apply rearrangement**: Swap the first Green card (position 4) with the first position (1).

## Cautions
- Assumes the rule applies consistently for BOTH_RIGHT cases with K2.
- If the Green cards are not in the right half, this rule does not apply. Use alternative rules for SPLIT or BOTH_LEFT cases.
- The queue remains unchanged if the rule is not triggered (e.g., if the Green cards are in the left half).

Current observations and environment feedback always override this skill.