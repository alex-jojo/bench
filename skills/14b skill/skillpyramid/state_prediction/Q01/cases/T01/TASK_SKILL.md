# Queue Prediction for K3 (Green) in BOTH_RIGHT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the final queue state after pressing K3 when both green cards are in the right half (positions 4-6).

## Possible Strategies
1. Identify both green cards in the current queue
2. Verify they are in positions 4-6 (BOTH_RIGHT case)
3. Apply K3-specific rule for BOTH_RIGHT branch: swap the two green cards
4. Maintain all other cards in their original positions

## Retrieved Lessons
- From state-prediction-q01-h12: When both green cards are in the right half (BOTH_RIGHT), pressing K3 swaps them (e.g., positions 4 and 5 swapped).
- From branch-aware-color-card-manipulation: Position-dependent transformations for color-specific keys follow consistent patterns.

## Execution Checklist
1. Confirm the current queue: [B87, R27, B53, G28, G26, R85]
2. Identify green cards: G28 (position 4), G26 (position 5)
3. Verify BOTH_RIGHT branch: Both green cards are in positions 4-6
4. Apply K3-BOTH_RIGHT rule: Swap G28 and G26
5. Resulting queue: [B87, R27, B53, G26, G28, R85]

## Cautions
- This rule assumes no additional constraints or exceptions for this specific configuration
- Requires precise identification of card positions (1-based indexing)
- Only applies when both inspected color cards are in the right half

Current observations and environment feedback always override this skill.