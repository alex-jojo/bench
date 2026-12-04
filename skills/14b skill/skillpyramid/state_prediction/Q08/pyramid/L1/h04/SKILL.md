---
name: state-prediction-q08-h04
description: |
  Provisional Skill for Instance Q08 with atomic inspection delegation
---

# Provisional Skill for Instance Q08

## Purpose
Determine key presses for specific card configurations using instance-specific swap rules while delegating core inspection logic to a shared atomic skill.

## When to Use
Use when executing key presses (K1, K2, or K3) based on the spatial arrangement of the assigned color cards (G for K1, R for K2, B for K3).

## Inputs / Expected Context
- Current queue state with six distinct cards
- Key pressed (K1, K2, or K3) with its assigned color (G, R, or B)
- Instance-specific swap rules for the key and configuration (BOTH_LEFT, BOTH_RIGHT, SPLIT)
- [reuse skill: color-position-inspection-and-action | when: determining key press actions | provides: configuration-based rule application]

## Workflow
1. [reuse skill: color-position-inspection-and-action | when: determining key press actions | provides: configuration-based rule application]
2. Apply the instance-specific swap rule for the identified configuration and key:
   - For K1 (G): Use rules defined in observed cases (BOTH_LEFT, BOTH_RIGHT, SPLIT).
   - For K2 (R): Use rules defined in observed cases (BOTH_RIGHT, SPLIT).
   - For K3 (B): Rules are untested and require further validation.

## Verification
- Confirm that the shared inspection skill correctly identified the card configuration.
- Verify that the instance-specific swap rule for the key and configuration was applied as specified.
- Explicitly note unresolved cases and avoid untested configurations.

## Constraints / Guardrails
- Specific rules for each key and configuration are instance-specific and must be defined externally.
- The same key and configuration always apply the same rule (no variability within a single instance).
- Unresolved cases (e.g., untested configurations) should be explicitly noted and avoided unless validated.
- K3 (B) rules are untested and require further validation before use.

## Output
- A determined action (swap/move rule) based on the key and configuration of the assigned color cards, using instance-specific rules where defined.
