---
name: state-prediction-q08-h09
description: |
  Provisional Skill for Instance Q08 using color-position inspection
---

# Provisional Skill for Instance Q08

## Purpose
Predict key press outcomes for Q08 instance by delegating card position analysis to the color-position-inspection-and-action atomic skill, with instance-specific rule application.

## When to Use
Use when executing key presses (K1, K2, K3) in the Q08 instance, requiring position-based card manipulation rules.

## Inputs / Expected Context
- Current queue state with six distinct cards
- Key pressed (K1, K2, or K3)
- Instance-specific rule definitions for each key/configuration pair (BOTH_LEFT, BOTH_RIGHT, SPLIT)

## Workflow
1. [reuse skill: color-position-inspection-and-action | when: key press requires position-based action | provides: determined swap/move rule]
2. Apply the returned rule from the inspection skill to execute the specific card manipulation for the Q08 instance.

## Verification
- Confirm the inspection skill correctly identified the color pair and configuration
- Validate the returned rule matches the Q08 instance's predefined behavior for the key/configuration
- Ensure the rule execution produces the expected queue transformation

## Constraints / Guardrails
- Specific rules for each key/configuration must be defined in the instance's rule set
- Unconfirmed configurations (e.g., K1 with SPLIT) should be explicitly noted and avoided
- Rule application must follow the exact parameters defined in the inspection skill's output

## Output
- Executed card swap/move operation based on Q08 instance rules for the pressed key and current queue state
