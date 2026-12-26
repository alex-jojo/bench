# Predict Queue After Key Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for card permutation tasks after pressing a key with known color inspection rules and branch classification.

## Possible Strategies
1. Identify target color cards for the pressed key (K2 inspects R).
2. Classify their position branch (BOTH_LEFT/SPLIT/BOTH_RIGHT).
3. Apply the key-branch-specific permutation rule.
4. Generate the new queue state.

## Retrieved Lessons
- **inspect-color-determine-branch-for-permutation**: Confirms the branch classification for the inspected color (R in this case).
- **state-prediction-q03-h07**: For K2 (R) with branch BOTH_RIGHT, swap positions 2 ↔ 6.
- **state-prediction-q03-h14**: Confirms K2 (R) with BOTH_RIGHT swaps positions 2 ↔ 6.
- **state-prediction-q03-h17**: Confirms K2 (R) with BOTH_RIGHT swaps positions 2 ↔ 6.

## Execution Checklist
1. **Verify current queue**: [G69, G61, B8, B9, R70, R65]
2. **Identify R cards**: R70 (position 5), R65 (position 6)
3. **Classify branch**: BOTH_RIGHT (both R cards in positions 4–6)
4. **Apply K2 permutation for BOTH_RIGHT**: Swap positions 2 ↔ 6
   - Position 2: G61 → Position 6
   - Position 6: R65 → Position 2
5. **Generate new queue**: [G69, R65, B8, B9, R70, G61]

## Cautions
- Permutation rules are derived from limited observations and may not cover all edge cases.
- Assumes consistent rule application for the same key-branch pair.
- Depends on accurate color position identification and branch classification.

Current observations and environment feedback always override this skill.