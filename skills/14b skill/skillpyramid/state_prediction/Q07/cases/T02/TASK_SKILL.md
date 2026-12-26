# Q07 K2-BOTH_RIGHT Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (which inspects color R) when both R cards are in positions 4–6 (BOTH_RIGHT) in Instance Q07.

## Possible Strategies
1. Identify the two R cards in the current queue (positions 4 and 6: R61 and R34).
2. Apply the K2-BOTH_RIGHT rule from observed trajectories: R cards move to positions 3–4, swapping with cards in positions 2–3.
3. Construct the new queue based on the permutation of positions 2–4 and the movement of R cards.

## Retrieved Lessons
- **q07-rearrangement-pattern**: Provides the general framework for conditional queue rearrangement based on key-branch logic.
- **state-prediction-q07-h19**: Confirms that for K2-BOTH_RIGHT, R cards move to positions 3–4, swapping with cards in positions 2–3.
- **state-prediction-q07-h03**: Validates that K2 actions involve position swaps when the inspected color is in the right half.

## Execution Checklist
1. **Validate Position Case**: Confirm both R cards are in positions 4–6 (BOTH_RIGHT).
2. **Apply Permutation Rule**: Swap positions 2–3 with R cards in positions 4–6.
   - Move R61 (pos4) to position 3.
   - Move R34 (pos6) to position 4.
   - Move B33 (pos2) to position 5.
   - Move G63 (pos3) to position 2.
3. **Construct New Queue**:
   - Position 1: G45 (unchanged)
   - Position 2: G63 (from pos3)
   - Position 3: R61 (from pos4)
   - Position 4: R34 (from pos6)
   - Position 5: B33 (from pos2)
   - Position 6: B59 (unchanged)

## Cautions
- This rule assumes consistent behavior for K2-BOTH_RIGHT based on observed trajectories. Unobserved variations may exist.
- If the R cards are not in positions 4–6, this rule does not apply.
- Always validate the position case before applying the permutation.

Current observations and environment feedback always override this skill.