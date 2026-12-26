# Predict Queue After Key Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing a key (K1, K2, K3) by applying key-specific permutation rules based on the inspected color's branch classification (BOTH_LEFT, SPLIT, BOTH_RIGHT).

## Possible Strategies
1. Use the `inspect-color-determine-branch-for-permutation` skill to classify the branch for the key's inspected color.
2. Apply the key-specific permutation rule for the determined branch.
3. Generate the new queue state using the permutation rule.

## Retrieved Lessons
- **inspect-color-determine-branch-for-permutation**: Provides the logic to determine the branch (BOTH_LEFT/SPLIT/BOTH_RIGHT) for the inspected color based on card positions.
- **state-prediction-q03-h07**: Confirms that for K1 (G) with branch BOTH_RIGHT, positions 2 and 6 are swapped.
- **state-prediction-q03-h14**: Validates that for K1 (G) with branch BOTH_RIGHT, positions 2 and 6 are swapped.

## Execution Checklist
1. **Identify the key's inspection color** (K1: G, K2: R, K3: B).
2. **Determine the branch** (BOTH_LEFT, SPLIT, BOTH_RIGHT) for the two cards of the inspected color using the `inspect-color-determine-branch-for-permutation` logic.
3. **Apply the key-specific permutation rule**:
   - **K1 (G)** with **BOTH_RIGHT**: Swap positions 2 and 6.
4. **Generate the new queue state** by applying the permutation rule to the current queue.

## Cautions
- Ensure the branch classification is accurate before applying any permutation rule.
- Conflicting rules may exist for different instances; prioritize rules explicitly tied to the current instance (Q03).
- If no explicit rule exists for a key-branch combination, avoid making assumptions and document the uncertainty.

Current observations and environment feedback always override this skill.