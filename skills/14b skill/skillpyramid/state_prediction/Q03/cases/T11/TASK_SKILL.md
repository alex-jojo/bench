# Predict Queue After Key Press (Q03)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing a key (K1, K2, K3) based on color inspection, branch classification (BOTH_LEFT/SPLIT/BOTH_RIGHT), and key-specific permutation rules.

## Possible Strategies
1. Use the `inspect-color-determine-branch-for-permutation` skill to identify the branch for the key's color.
2. Apply the key-specific permutation rule for the determined branch, as documented in state-prediction-q03-h11 and other related skills.
3. For K3 with SPLIT branch, rotate the entire queue left by one position.

## Retrieved Lessons
- **inspect-color-determine-branch-for-permutation**: Provides branch classification for color inspection (BOTH_LEFT/SPLIT/BOTH_RIGHT).
- **state-prediction-q03-h11**: Confirms that for K3 with SPLIT branch, the entire queue is rotated left by one position.
- **state-prediction-q03-h07**: Observes that K3 SPLIT results in a left rotation, aligning with h11's rule.

## Execution Checklist
1. **Identify the key's inspected color**:
   - K1: Green (G)
   - K2: Red (R)
   - K3: Blue (B)

2. **Locate both cards of the inspected color** in the current queue:
   - For K3 (B), find both blue cards (B55 and B12 in the current queue).

3. **Determine the branch**:
   - If one blue card is in positions 1–3 and the other in 4–6, the branch is **SPLIT**.

4. **Apply the key-specific permutation rule** for the branch:
   - For **K3 with SPLIT**, rotate the entire queue **left by one** position.

5. **Compute the new queue state**:
   - Original queue: [R27, G45, B55, R55, G99, B12]
   - After rotating left by one: [G45, B55, R55, G99, B12, R27]

## Cautions
- Permutation rules are derived from limited observations and may not cover all edge cases.
- Only apply rules confirmed by multiple retrieved skills (e.g., h11 and h07 for K3 SPLIT).
- If the branch is not SPLIT for K3, use the corresponding rule from other retrieved skills (e.g., BOTH_LEFT or BOTH_RIGHT).

Current observations and environment feedback always override this skill.