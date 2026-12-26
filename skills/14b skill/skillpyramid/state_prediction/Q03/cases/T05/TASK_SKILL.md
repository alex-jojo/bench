# Predict Queue After Key Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing a key (K1, K2, or K3) by applying key-specific permutation rules based on the branch classification (BOTH_LEFT, SPLIT, BOTH_RIGHT) for the inspected color.

## Possible Strategies
1. **Identify the inspected color** based on the key pressed (K1: G, K2: R, K3: B).
2. **Determine the branch** (BOTH_LEFT, SPLIT, BOTH_RIGHT) by locating both cards of the inspected color in the queue.
3. **Apply the key-specific permutation rule** for the determined branch.
4. **Generate the next_state** by rearranging the queue according to the rule.

## Retrieved Lessons
- **inspect-color-determine-branch-for-permutation**: Provides methodology to classify the branch (BOTH_LEFT, SPLIT, BOTH_RIGHT) based on the positions of the two inspected color cards.
- **state-prediction-q03-h11**: Confirms that for K1 (G) with SPLIT branch, the rule is to **swap positions 1 and 3**.

## Execution Checklist
1. **Inspect the color** assigned to the key (K1: G).
2. **Identify the positions** of both green cards in the current queue:
   - G94 is at position 2.
   - G1 is at position 6.
3. **Classify the branch** as SPLIT (one card in positions 1–3, one in 4–6).
4. **Apply the permutation rule** for K1 (G) with SPLIT branch:
   - Swap positions 1 and 3.
5. **Generate the next_state**:
   - Original queue: [B1, G94, B30, R58, R74, G1]
   - After swapping positions 1 and 3: [B30, G94, B1, R58, R74, G1]

## Cautions
- This skill assumes the rule for K1 (G) with SPLIT branch is to swap positions 1 and 3, as derived from state-prediction-q03-h11. If this rule changes, the prediction will be incorrect.
- No explicit rule table is provided, so the skill relies on observed patterns from retrieved skills.
- Ensure the current observation matches the assumptions made in the retrieved skills (e.g., consistent rules for key-case pairs).

Current observations and environment feedback always override this skill.