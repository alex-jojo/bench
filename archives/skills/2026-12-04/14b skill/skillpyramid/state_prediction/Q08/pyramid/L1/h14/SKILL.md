---
name: state-prediction-q08-h14
description: |
  Skill for Instance Q08 with delegated position inspection logic
---

# State Prediction for Instance Q08

## Purpose
Apply instance-specific swap rules for key presses (K1, K2, K3) based on observed card configurations in trajectory H14.

## When to Use
Use when executing key presses for Instance Q08, where specific swap rules apply based on the spatial arrangement of the assigned color cards.

## Inputs / Expected Context
- Current queue state with six distinct cards
- Key pressed (K1, K2, or K3) with its assigned color (G, R, or B)
- Instance-specific rule set for the key and configuration (BOTH_LEFT, BOTH_RIGHT, SPLIT)

## Workflow
1. [reuse skill: color-position-inspection-and-action | when: determining key press action | provides: configuration-based swap rule]
2. For K1 (G):
   - Apply rule: BOTH_RIGHT → swap 1↔5, SPLIT → swap 1↔4
3. For K2 (R):
   - Apply rule: BOTH_LEFT → swap 1↔4
4. For K3 (B):
   - Apply rule: BOTH_RIGHT → swap 1↔2
5. Execute the determined swap action.

## Verification
- Confirm the correct key-color assignment (K1:G, K2:R, K3:B)
- Validate that the instance-specific rules were passed to the inspection skill
- Ensure the swap action matches the observed rules for trajectory H14

## Constraints / Guardrails
- Rules are limited to observed configurations (BOTH_RIGHT for K1, BOTH_LEFT for K2, BOTH_RIGHT for K3)
- Unobserved configurations (K1:BOTH_LEFT, K2:SPLIT/BOTH_RIGHT, K3:SPLIT/BOTH_LEFT) must be explicitly avoided
- Single-trajectory validation means rules may not be universally applicable

## Output
- Executed swap action based on observed configuration rules for Instance Q08
