---
name: state-prediction-q08-h02
description: |
  Provisional Skill for Instance Q08 with atomic inspection delegation
---

# Provisional Skill for Instance Q08

## Purpose
Delegate card-position inspection and rule application to the atomic color-position-inspection-and-action skill, while documenting instance-specific rule parameters and unresolved cases.

## When to Use
Use when executing key presses (K1, K2, K3) for instance Q08, requiring color-specific position inspection and configuration-based actions.

## Inputs / Expected Context
- Current queue state with six distinct cards
- Key pressed (K1, K2, or K3) with its assigned color (G, R, or B)
- Instance-specific rule parameters:
  - K1 (G): 
    - SPLIT: Move right G card to end
    - BOTH_LEFT: Move second G card in left half to end
  - K2 (R): 
    - SPLIT: Move right R card to end
    - BOTH_LEFT: Swap first R to position 2 and second R to position 4
  - K3 (B): 
    - SPLIT: Move right B card to front
    - BOTH_LEFT: No observed effect (unresolved)

## Workflow
1. [reuse skill: color-position-inspection-and-action | when: key press requires position-based action | provides: determined swap/move rule]
2. Apply the instance-specific rule parameters from Inputs to the atomic inspection process
3. Execute the resulting action (move/swaps) as determined by the atomic skill

## Verification
- Confirm the atomic skill correctly identified the target color cards and their configuration
- Validate that the instance-specific rule parameters were applied as documented
- Verify unresolved cases are explicitly noted and not executed unless validated

## Constraints / Guardrails
- Unresolved cases (K3 BOTH_RIGHT, K1/K2 BOTH_RIGHT) must be explicitly avoided unless validated
- Rule parameters are fixed for this instance and must not be modified during execution
- The atomic skill's constraints about consistent rule application per configuration must be respected

## Output
- Executed action based on instance-specific rules applied through the color-position-inspection-and-action atomic skill

## Unresolved Cases
- The effect of K3 when both B cards are in the right half is untested
- The behavior of K1/K2 when both cards of the inspected color are in the right half is not observed in this trajectory

## Note
These rules are provisional and based on single examples. Alternative explanations remain possible, but the atomic inspection process is now abstracted to a reusable lower-level skill.
