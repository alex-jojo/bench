# Predict Queue After Key Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing a key (K1/K2/K3) based on color inspection, branch classification (BOTH_LEFT/SPLIT/BOTH_RIGHT), and key-specific permutation rules.

## Possible Strategies
1. Identify the inspected color based on the key pressed (K1: G, K2: R, K3: B).
2. Locate both cards of the inspected color in the queue and classify their positions as BOTH_LEFT, SPLIT, or BOTH_RIGHT.
3. Apply the key-specific permutation rule for the identified branch.
4. Compute the new queue state based on the rule.

## Retrieved Lessons
- **inspect-color-determine-branch-for-permutation**: Branch classification is determined by the positions of the two cards of the inspected color.
- **state-prediction-q03-h11**: K3 (B) with SPLIT branch requires rotating the entire queue left by one, moving the left B to position 1, the right B to position 5, and the original position 1 to position 6.

## Execution Checklist
1. **Inspect the color** for the key pressed (K3 → B).
2. **Identify positions** of both B cards in the current queue: B63 (position 2), B60 (position 6).
3. **Classify branch** as SPLIT (one card in positions 1–3, one in 4–6).
4. **Apply K3 (B) SPLIT rule**:
   - Move left B (position 2) to position 1.
   - Move right B (position 6) to position 5.
   - Move original position 1 (R90) to position 6.
5. **Compute new queue**:
   - New positions: [B63, G42, R75, G83, B60, R90].

## Cautions
- Permutation rules are specific to key/branch combinations and may not generalize across instances.
- Ensure branch classification matches the queue state before applying rules.
- This skill assumes consistent rules for K3 (B) SPLIT as observed in H11 and H07.

Current observations and environment feedback always override this skill.