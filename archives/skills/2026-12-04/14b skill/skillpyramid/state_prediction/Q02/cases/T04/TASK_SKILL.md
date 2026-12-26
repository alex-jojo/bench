# Predict Queue After K3 Press (R, BOTH_RIGHT)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K3 (which inspects color R) when both R cards are in positions 4–6 (BOTH_RIGHT).

## Possible Strategies
1. Identify the two R cards in the current queue.
2. Confirm their positions fall in the right half (positions 4–6).
3. Apply the K3 transformation rule for the BOTH_RIGHT case: swap the first R card (position 4) with the first card in the left half (position 1).
4. Compute the new queue configuration based on this swap.

## Retrieved Lessons
- **color-based-card-rearrangement-logic**: Provides the structural framework for conditional swaps based on color and position.
- **state-prediction-q02-h10**: Confirms the specific rule for K3 (R) when both R cards are in the right half: swap position 4 (first R) with position 1 (left half's first card).

## Execution Checklist
1. **Identify R cards**: From the current queue `[G9, B40, G36, R58, B9, R25]`, the R cards are **R58 (position 4)** and **R25 (position 6)**.
2. **Validate position case**: Both R cards are in positions 4–6 → satisfies **BOTH_RIGHT**.
3. **Apply transformation**: Swap position 1 (G9) with position 4 (R58).
4. **Compute new queue**:
   - Before: `[G9, B40, G36, R58, B9, R25]`
   - After swap: `[R58, B40, G36, G9, B9, R25]`

## Cautions
- This rule applies **only** when both R cards are in the right half. If they are split or both in the left, different rules may apply (untested in this context).
- No explicit rules are provided for K3 when R cards are in the left half or split (SPLIT case). Assume this rule is specific to BOTH_RIGHT.

Current observations and environment feedback always override this skill.