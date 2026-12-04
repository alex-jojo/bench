---
name: state-prediction-q08-h18
description: |
  Provisional Skill for Instance Q08 with atomic inspection/action delegation
---

# Provisional Skill for Instance Q08

## Purpose
Execute key-press actions for Q08 by delegating card position inspection and rule application to the `color-position-inspection-and-action` atomic skill, with instance-specific rules as external parameters.

## When to Use
Use when executing key presses (K1, K2, K3) for Q08, requiring configuration-based actions derived from card positions.

## Inputs / Expected Context
- Current queue state with six distinct cards
- Key pressed (K1, K2, or K3) with its assigned color (G, R, or B)
- Instance-specific rule set for the key and configuration (BOTH_LEFT, BOTH_RIGHT, SPLIT) defined externally

## Workflow
1. [reuse skill: color-position-inspection-and-action | when: determining action for key press | provides: configuration-based swap/move rule]
2. Apply the returned action from the atomic skill, using the instance-specific rules defined for Q08 (e.g., K1-SPLIT swaps positions 1 and 4).

## Verification
- Confirm the atomic skill correctly identified the target color cards and their configuration.
- Validate the returned action matches the predefined rules for Q08 (e.g., K1-SPLIT triggers position 1↔4 swap).

## Constraints / Guardrails
- Instance-specific rules for Q08 must be explicitly defined and validated externally.
- Unresolved cases (e.g., K1-BOTH_LEFT, K2-BOTH_RIGHT) require explicit validation before use.
- The atomic skill's rule application is deterministic per configuration and key.

## Output
- Executed action (swap/move) based on Q08's predefined rules for the key and configuration.
