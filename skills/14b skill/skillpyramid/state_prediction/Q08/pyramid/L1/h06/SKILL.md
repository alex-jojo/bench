---
name: state-prediction-q08-h06
description: |
  Provisional Skill for Instance Q08 with atomic inspection delegation
---

# Provisional Skill for Instance Q08

## Purpose
Apply instance-specific card manipulation rules for K2 (R) and K3 (B) based on observed behavior patterns, using a lower-level inspection and action framework.

## When to Use
Use when executing key presses for:
- K3 (B) in SPLIT configuration (observed behavior)
- K2 (R) in BOTH_LEFT configuration (observed behavior)

## Inputs / Expected Context
- Current queue state with six distinct cards
- Key press (K2 or K3) with its assigned color (R or B)
- Predefined rule set for:
  - K2 (R) in BOTH_LEFT: Move first non-R card from right half (pos 4–6) to front
  - K3 (B) in SPLIT: Move right B card to front and left B card to end

## Workflow
1. [reuse skill: color-position-inspection-and-action | when: key press requires configuration-based action | provides: determined card manipulation rule]
2. Execute the rule from the inspection result:
   - For K3 (B) in SPLIT: Move right B card to front and left B card to end
   - For K2 (R) in BOTH_LEFT: Move first non-R card from right half (pos 4–6) to front

## Verification
- Confirm the inspection skill correctly identified card positions and configuration
- Verify the applied rule matches the predefined behavior for the key and configuration
- Ensure no untested configurations (BOTH_LEFT/BOTH_RIGHT for K3, SPLIT/BOTH_RIGHT for K2) are executed

## Constraints / Guardrails
- Only supports K2 (R) in BOTH_LEFT and K3 (B) in SPLIT configurations (observed cases)
- Unresolved cases: No rules defined for K1 (G), K3 in BOTH_LEFT/BOTH_RIGHT, or K2 in SPLIT/BOTH_RIGHT
- Rules must be explicitly defined in the input context for each key/configuration pair

## Output
- Executed card manipulation action based on predefined rules for K2 (R) and K3 (B) in specific configurations
