---
name: state-prediction-q08-h13
description: |
  Provisional Skill for Instance Q08 with reused inspection logic
---

# Provisional Skill for Instance Q08

## Purpose
Execute key-specific card rearrangement rules for observed configurations in H13, leveraging a shared inspection-and-action mechanism.

## When to Use
Use when processing key presses (K2 for Red, K3 for Blue) in the specific context of H13's observed card configurations.

## Inputs / Expected Context
- Current queue state with six distinct cards
- Key pressed (K2 or K3) with its assigned color (R or B)
- Instance-specific rule set for:
  - K2 (R): BOTH_LEFT → move position 4 to front; SPLIT → untested
  - K3 (B): BOTH_RIGHT → rotate first three left by two; SPLIT → move position 6 to front
- [reuse skill: color-position-inspection-and-action | when: key press requires position-based action | provides: configuration analysis and rule application]

## Workflow
1. [reuse skill: color-position-inspection-and-action | when: key press requires position-based action | provides: configuration analysis and rule application]
2. For K2 (Red):
   - If BOTH_LEFT (positions 1–3), move position 4 to front (observed in H13 step 1)
3. For K3 (Blue):
   - If BOTH_RIGHT (positions 4–6), rotate first three cards left by two steps (observed in H13 steps 3–4)
   - If SPLIT, move position 6 to front (observed in H13 step 2)

## Verification
- Confirm the reused inspection logic correctly identifies card positions and configuration
- Validate that H13-specific rules (K2 BOTH_LEFT, K3 BOTH_RIGHT/SPLIT) are applied as observed
- Ensure untested configurations (K2 SPLIT, K3 BOTH_LEFT, K1) are explicitly noted

## Constraints / Guardrails
- Only applies to H13's observed configurations (K2 BOTH_LEFT, K3 BOTH_RIGHT/SPLIT)
- K1 (Green) and untested configurations remain unresolved
- Instance-specific rules must be explicitly defined in Inputs
- Reuse reference assumes consistent rule application per key/configuration

## Output
- A queue state modified according to H13's observed key-specific rules
