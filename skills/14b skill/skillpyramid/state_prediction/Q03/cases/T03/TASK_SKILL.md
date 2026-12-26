# Predict Queue After Key Press (K2)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (inspect color R) with a known position case (SPLIT) using key-specific permutation rules.

## Possible Strategies
1. Confirm the branch classification (SPLIT) for K2's inspected color (R).
2. Apply the permutation rule for K2 with SPLIT case: swap positions 1 and 3.
3. Generate the new queue state based on the applied rule.

## Retrieved Lessons
- **inspect-color-determine-branch-for-permutation**: Confirmed the branch is SPLIT (one R card in positions 1–3, one in 4–6).
- **state-prediction-q03-h07**: For K2 (R) with SPLIT, swap positions 1 and 3 (e.g., G20 ↔ B40 in trajectory H07, step 6).
- **state-prediction-q03-h11**: Confirms K2 (R) SPLIT triggers position 1 ↔ 3 swap.

## Execution Checklist
1. **Verify branch classification**:
   - Inspect color R (K2).
   - Locate both R cards: R60 (position 2) and R89 (position 6).
   - Confirm SPLIT case (one in positions 1–3, one in 4–6).

2. **Apply K2 permutation for SPLIT**:
   - Swap positions 1 and 3 in the current queue:
     - Original positions: [G37, R60, B28, G89, B21, R89]
     - After swap: [B28, R60, G37, G89, B21, R89]

3. **Output the new queue state**:
   - Final queue: B28, R60, G37, G89, B21, R89

## Cautions
- This rule applies only to K2 with SPLIT branch (confirmed by observation).
- No evidence exists for K2's permutation behavior in other branches (BOTH_LEFT/BOTH_RIGHT).
- Ensure the branch classification matches the actual card positions before applying the rule.

Current observations and environment feedback always override this skill.