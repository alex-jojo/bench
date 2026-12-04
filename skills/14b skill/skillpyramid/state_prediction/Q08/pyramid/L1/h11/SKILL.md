---
name: state-prediction-q08-h11
description: |
  Instance-specific rules for Q08, delegating position inspection to lower-level skill
---

# State Prediction for Instance Q08

## Purpose
Apply instance-specific swap rules for K1 and K2 based on card positions, delegating position inspection and configuration analysis to a shared atomic skill.

## When to Use
Use when executing key presses (K1 or K2) in instance Q08, after delegating position inspection to the shared color-position-inspection-and-action skill.

## Inputs / Expected Context
- Current queue state with six distinct cards
- Key pressed (K1 or K2)
- Instance-specific rule definitions for:
  - K1 (G) - SPLIT case: Swap positions 1 and 4
  - K2 (R) - BOTH_LEFT case: Swap positions 1 and 4

## Workflow
1. [reuse skill: color-position-inspection-and-action | when: key press requires position analysis | provides: determined configuration and rule]
2. If the shared skill returns a rule for K1 (G) in SPLIT configuration, execute position 1 ↔ 4 swap.
3. If the shared skill returns a rule for K2 (R) in BOTH_LEFT configuration, execute position 1 ↔ 4 swap.
4. For unresolved configurations (e.g., K2 with SPLIT or BOTH_RIGHT, K3 cases), explicitly avoid execution until rules are validated.

## Verification
- Confirm the shared skill correctly identified card positions and configuration
- Verify the instance-specific rule matches the returned configuration
- Ensure no action is taken for unresolved cases

## Constraints / Guardrails
- Only execute swaps for resolved configurations (K1-SPLIT, K2-BOTH_LEFT)
- K2-SPLIT and K2-BOTH_RIGHT cases remain untested and must be explicitly excluded
- K3 behavior is entirely unobserved in this instance

## Output
- Executed swap action (position 1 ↔ 4) for validated configurations
- No action for unresolved configurations
