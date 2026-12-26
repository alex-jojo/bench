# Queue Prediction for K2 Press (G Color, BOTH_RIGHT Case)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K2 when both G cards are in positions 4-6 (BOTH_RIGHT case) in instance Q11.

## Possible Strategies
Apply the K2-BOTH_RIGHT permutation rule: rotate the entire queue left once, moving the first card to the end position.

## Retrieved Lessons
- **q11-key-branch-permutation-logic**: Establishes the framework for key-branch permutation, emphasizing branch classification and rule application.
- **state-prediction-q11-h02**: Confirms that K2 with BOTH_RIGHT branch triggers a left rotation of the entire queue.
- **state-prediction-q11-h13**: Provides context on key-specific rules, though not directly applicable to this branch.

## Execution Checklist
1. Verify the current queue: [B93, B44, R64, G50, R65, G52]
2. Identify G cards: positions 4 (G50) and 6 (G52)
3. Confirm BOTH_RIGHT branch (both G cards in positions 4-6)
4. Apply K2-BOTH_RIGHT rule: rotate queue left once
5. Compute new queue: [B44, R64, G50, R65, G52, B93]

## Cautions
- This rule is specific to K2-BOTH_RIGHT in instance Q11 and may not generalize to other keys or branches.
- Ensure branch classification is accurate before applying the rule.
- No rule table is provided, so rely on observed patterns from trajectory H02.

Current observations and environment feedback always override this skill.