---
name: state-prediction-q08-h16
description: |
  Provisional Skill for Instance Q08 using color-position-inspection-and-action
---

# Provisional Skill for Instance Q08

## Purpose
Apply instance-specific rules for key presses (K1, K2, K3) based on configuration detection and rule application delegated to color-position-inspection-and-action.

## When to Use
Use when executing key presses (K1, K2, K3) in instance Q08 where card configurations (BOTH_LEFT, BOTH_RIGHT, SPLIT) require specific rule-based actions.

## Inputs / Expected Context
- Current queue state with six distinct cards
- Key press (K1, K2, or K3) with its assigned color (G, R, or B)
- Predefined instance-specific rules for the key and configuration (BOTH_LEFT, BOTH_RIGHT, SPLIT)

## Workflow
1. [reuse skill: color-position-inspection-and-action | when: key press requires configuration-based action | provides: determined card configuration and applicable rule]
2. Apply the instance-specific rule for the key and configuration:
   - For K1 (G) in *Split Case*: Swap the first element of the left half with the first element of the right half.
   - For K2 (R) in *Split Case*: Move the right R card to the left half, shifting other cards accordingly.
   - For K3 (B) in *BOTH_LEFT*: Move both B cards to the right half, swapping their positions.
   - For K3 (B) in *Split Case*: Move the right B card to the left half (position 2).

## Verification
- Confirm the color-position-inspection-and-action skill correctly identified the card configuration.
- Verify the instance-specific rule was applied as specified for the key and configuration.

## Constraints / Guardrails
- Specific rules for each key and configuration are instance-specific and must be defined externally.
- The same key and configuration always apply the same rule (no variability within a single instance).
- Unresolved cases (e.g., untested configurations) should be explicitly noted and avoided unless validated.
- The color-position-inspection-and-action skill must be invoked before applying any rule-based action.

## Output
- Executed action based on the key press and configuration-specific rule for instance Q08.
