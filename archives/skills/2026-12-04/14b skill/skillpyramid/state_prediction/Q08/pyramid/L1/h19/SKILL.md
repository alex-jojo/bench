---
name: state-prediction-q08-h19
description: |
  Skill for Instance Q08 with atomic inspection delegation
---

# State Prediction for Instance Q08

## Purpose
Determine key press actions for Instance Q08 by applying instance-specific rules to card configurations, using a standardized inspection process.

## When to Use
Use when executing key presses (K1, K2, K3) in Instance Q08 based on the spatial arrangement of cards of the assigned color (G, R, B).

## Inputs / Expected Context
- Current queue state with six distinct cards
- Key pressed (K1, K2, or K3)
- Instance-specific rule set for the key and configuration (BOTH_LEFT, BOTH_RIGHT, SPLIT)

## Workflow
1. [reuse skill: color-position-inspection-and-action | when: key press requires position-based action | provides: determined swap/move rule]
2. Execute the action returned by the inspection skill.

## Verification
- Confirm the inspection skill correctly identified the color pair and configuration
- Verify the action returned by the inspection skill was applied as documented
- Check for unresolved cases requiring additional testing

## Constraints / Guardrails
- Only applies to Instance Q08 with the documented rule set
- Unresolved cases (SPLIT configurations, BOTH_RIGHT for K1/K3) require explicit validation
- Rules are instance-specific and must be defined externally
- The same key and configuration always apply the same rule within this instance

## Output
- Executed action based on the key, card configuration, and instance-specific rules
