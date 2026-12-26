---
name: state-prediction-q08-h05
description: |
  Provisional Skill for Instance Q08 using color-position-inspection-and-action
---

# Provisional Skill for Instance Q08

## Purpose
Execute key press actions for instance Q08 by delegating configuration-based card swaps to the color-position-inspection-and-action atomic skill, using instance-specific rules for K1, K2, and K3.

## When to Use
Use when executing key presses (K1, K2, K3) in instance Q08, where actions depend on the spatial configuration of the assigned color cards (G, R, B).

## Inputs / Expected Context
- Current queue state with six distinct cards
- Key press (K1, K2, or K3) with its assigned color (G, R, or B)
- Instance-specific rule set for Q08:
  - **K1 (G):**  
    - SPLIT → swap positions 1 and 4  
  - **K2 (R):**  
    - SPLIT → swap positions 3 and 5  
  - **K3 (B):**  
    - BOTH_RIGHT → swap positions 1 and 3  
    - SPLIT → swap positions 1 and 6  

## Workflow
1. [reuse skill: color-position-inspection-and-action | when: key press requires configuration-based action | provides: determined swap/move rule]
2. Apply the instance-specific rule for the key and configuration returned by the reused skill:
   - For K1 (G), use "SPLIT → swap 1-4" if applicable.
   - For K2 (R), use "SPLIT → swap 3-5" if applicable.
   - For K3 (B), use "BOTH_RIGHT → swap 1-3" or "SPLIT → swap 1-6" based on configuration.

## Verification
- Confirm the reused skill correctly identified the color pair and configuration.
- Validate the applied swap/move rule matches the instance-specific Q08 rule set.
- Ensure unresolved cases (e.g., K1/BOTH_LEFT) are explicitly excluded unless validated.

## Constraints / Guardrails
- Only applies to instance Q08; rules are not generalizable.
- Unresolved configurations (e.g., K1/BOTH_LEFT) must be explicitly noted and avoided.
- Rules for K1, K2, K3 are fixed for Q08 and must not be modified.

## Output
- Executed key press action (card swap/move) based on Q08's instance-specific rules and the configuration detected by color-position-inspection-and-action.
