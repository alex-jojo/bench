---
name: state-prediction-q08-h08
description: |
  Provisional Skill for Instance Q08 with atomic inspection delegation
---

# State Prediction for Q08 (Revised)

## Purpose
Execute key press actions for Q08 instance by inspecting card positions through a reusable inspection framework and applying instance-specific rules.

## When to Use
Use when executing key presses (K1, K2, K3) in Q08 instance, relying on predefined position-based rules for color card configurations.

## Inputs / Expected Context
- Current queue state with six distinct cards
- Key pressed (K1, K2, or K3) with its assigned color (G, R, or B)
- Instance-specific rule set:
  - K1 (G): BOTH_RIGHT → swap positions 1 and 5
  - K2 (R): SPLIT → move left R to 6, right R to 3
  - K3 (B): BOTH_LEFT → swap positions 2 and 6

## Workflow
[reuse skill: color-position-inspection-and-action | when: key press requires position-based action | provides: determined swap/move rule]
Apply the instance-specific rule corresponding to the detected configuration (BOTH_LEFT, BOTH_RIGHT, SPLIT) for the pressed key.

## Verification
- Confirm the reused inspection skill correctly identified the color pair and configuration
- Validate that the instance-specific rule was applied as defined in Inputs
- Ensure unresolved configuration cases remain explicitly untested

## Constraints / Guardrails
- Only applies to Q08 instance with the specified rules
- Unresolved cases (e.g., K1 with SPLIT configuration) must be explicitly avoided
- Instance-specific rules are required as external input parameters

## Output
- Executed swap/move action based on Q08's predefined rules for the key and card configuration
