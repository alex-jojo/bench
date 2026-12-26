# Queue-Rearrangement K3 Blue Right

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 when blue cards are in the right half (positions 4-6) based on deterministic rules derived from prior observations.

## Possible Strategies
Apply the key-specific rule for K3 when blue cards are in the right half. Based on observed patterns, pressing K3 under this condition swaps the leftmost blue card (position 5) with the card in position 3.

## Retrieved Lessons
- **color-rearrangement-key-abstract-pattern**: Rules are deterministic and specific to key-color-position triples. K3's effect on blue cards depends on their spatial distribution.
- **state-prediction-q11-h10**: When K3 is pressed with blue cards in positions 5 and 6 (BOTH_RIGHT), the left blue card moves to position 3 and the card in position 3 moves to position 6.
- **state-prediction-q11-h12**: While primarily focused on split cases, the framework confirms that key-specific rules must be applied based on the observed distribution.

## Execution Checklist
1. **Verify blue card positions**: Confirm both blue cards are in positions 4-6 (BOTH_RIGHT).
2. **Identify target cards**: Locate the leftmost blue card (position 5) and the card in position 3.
3. **Apply K3 rule**: Swap the leftmost blue card (position 5) with the card in position 3.
4. **Generate result**: The queue will have the swapped cards, with the blue card now in position 3 and the original position 3 card in position 6.

## Cautions
- This rule applies only when blue cards are strictly in the right half (positions 4-6). If their distribution differs, the rule may not apply.
- The observed rule for K3 in this case is based on limited data (H10 trajectory). Unobserved cases (e.g., different initial positions) may behave differently.
- Always validate the blue card positions before applying the transformation to avoid incorrect predictions.

Current observations and environment feedback always override this skill.