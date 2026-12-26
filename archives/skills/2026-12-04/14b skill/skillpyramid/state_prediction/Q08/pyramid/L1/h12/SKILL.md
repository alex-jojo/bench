---
name: state-prediction-q08-h12
description: |
  Skill for Instance Q08 with delegated position inspection
---

# State Prediction for Instance Q08

## Purpose
Predict key press outcomes for Instance Q08 based on card positions and predefined rules, leveraging atomic inspection logic.

## When to Use
Use when determining the effect of pressing K1, K2, or K3 in Instance Q08 based on the current queue state and known configuration rules.

## Inputs / Expected Context
- Current queue state with six distinct cards
- Key pressed (K1, K2, or K3)
- Predefined rules for the instance:
  - K1 (G): BOTH_LEFT swaps G cards, SPLIT swaps left/right halves
  - K2 (R): BOTH_LEFT swaps left/right halves, SPLIT may trigger unrelated swaps
  - K3 (B): BOTH_LEFT has no observable effect

## Workflow
[reuse skill: color-position-inspection-and-action | when: key press requires position-based action | provides: determined swap/move rule]
- Apply the result of the inspection to the current queue state
- Note: K2's SPLIT behavior and K3's lack of effect under certain conditions require explicit validation

## Verification
- Confirm the reused inspection logic correctly identifies card positions and configuration
- Validate that instance-specific rules are applied as documented
- Verify unresolved cases (K2 split, K3 left-half inaction) are explicitly noted

## Constraints / Guardrails
- K2's SPLIT behavior and K3's left-half inaction remain unvalidated and require further testing
- Rule definitions are instance-specific and must be explicitly provided
- Do not assume consistency across keys; validate each key's behavior independently

## Output
- Predicted queue state after key press, including any swaps or moves based on instance-specific rules
