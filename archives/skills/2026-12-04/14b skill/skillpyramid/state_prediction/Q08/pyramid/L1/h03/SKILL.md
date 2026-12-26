---
name: state-prediction-q08-h03
description: |
  Provisional Skill for Instance Q08 with atomic inspection delegation
---

# Provisional Skill for Instance Q08

## Purpose
Apply instance-specific swap rules for key presses based on observed card configurations in trajectory H03, using a delegated inspection mechanism.

## When to Use
Use when executing key presses (K1, K3) in trajectory H03, where card configurations have been observed to produce specific swap patterns.

## Inputs / Expected Context
- Current queue state with six distinct cards
- Key pressed (K1 or K3) with its assigned color (G or B)
- Predefined rule set for the key and configuration (BOTH_LEFT, BOTH_RIGHT, SPLIT) as observed in H03

## Workflow
1. [reuse skill: color-position-inspection-and-action | when: inspecting card positions for key press | provides: configuration-based swap rule]
2. Execute the returned swap rule from the inspection skill:
   - For K1 (G):
     - BOTH_RIGHT: Swap positions 1 and 5
     - SPLIT: Swap positions 1 and 4
     - BOTH_LEFT: Swap positions 3 and 6
   - For K3 (B):
     - SPLIT: Swap positions 1 and 2, 5 and 6
     - BOTH_LEFT: Swap positions 2 and 6
     - BOTH_RIGHT: Swap positions 1 and 3, 2 and 4

## Verification
- Confirm the inspection skill correctly identified the card configuration
- Validate that the executed swap matches the predefined rule for the key and configuration
- Ensure no untested configurations are applied (e.g., K2/R rules)

## Constraints / Guardrails
- Rules are specific to trajectory H03 and may not generalize
- K2 (R) rules remain untested and should be avoided
- Configuration rules may vary across different instances

## Output
- Executed swap action based on observed key-configuration rules from trajectory H03
