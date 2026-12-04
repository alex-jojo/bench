---
name: state-prediction-r12-h04
description: |
  Provisional Skill for Instance H04 using shared CD toggle logic
---

# Provisional Skill for Instance H04

## Purpose
Predict track changes for button presses (K1, K2, K3) based on station relationships, with K2 delegating CD toggling to a shared atomic skill.

## When to Use
- K1 pressed: Predict track changes for AB inspection pair (with potential misalignment)
- K2 pressed: [reuse skill: toggle-cd-track-based-on-relationship | when: K2 pressed | provides: toggle CD track presence based on pre-press relationship state]
- K3 pressed: Predict track changes for BE inspection pair (with potential misalignment)

## Inputs / Expected Context
- Current track map state
- Relationship classifications for AB, CD, BE (direct/indirect/disconnected)

## Workflow
1. For K1 presses:
   - Check relationship state of A and B
   - Add AE track if disconnected (observed behavior)
   - Note potential misalignment with AB inspection pair
2. For K2 presses:
   - Delegate CD track toggling to [reuse skill: toggle-cd-track-based-on-relationship | when: K2 pressed | provides: toggle CD track presence based on pre-press relationship state]
3. For K3 presses:
   - Check relationship state of B and E
   - Add BD track if disconnected (observed behavior)
   - Note potential misalignment with BE inspection pair

## Verification
- Confirm K1 adds AE when A/B are disconnected
- Verify CD track toggles correctly via shared skill for K2
- Confirm K3 adds BD when B/E are disconnected

## Constraints / Guardrails
- K1/K3 behaviors may not align with their inspection pairs
- K2 strictly follows shared CD toggle logic
- No assumptions about unobserved relationship states

## Output
Predicted track changes for each button press, with K2 actions implemented via shared CD toggle capability
