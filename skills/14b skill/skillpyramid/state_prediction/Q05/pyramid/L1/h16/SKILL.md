---
name: state-prediction-q05-h16
description: |
  Skill for Instance Q05 with color-branch rearrangement delegation
---

# Instance Q05 - Color-Specific Queue Rearrangement

## Purpose
Execute key-specific queue permutations for Instance Q05 by delegating branch identification and permutation execution to the color-branch-rearrangement base component.

## When to Use
When processing key presses (K1/K2/K3) for Instance Q05, with known inspection colors (B/R/G) and branch configurations (BOTH_LEFT, BOTH_RIGHT, SPLIT).

## Inputs / Expected Context
- Current queue state with six distinct cards
- Inspection color mapping (K1: B, K2: R, K3: G)
- Pre-identified branch type for the inspected color

## Workflow
1. [reuse skill: color-branch-rearrangement | when: key press with valid branch | provides: queue permutation]
2. Apply the key-specific permutation rules validated in H16 trajectory (see details below)

## Verification
Confirm the queue matches the expected state from H16 trajectory for the executed key and branch type.

## Constraints / Guardrails
- Only applies to tested branch combinations from H16 (unobserved cases require validation)
- Depends on accurate branch type identification via the base component
- Does not handle edge cases where branch type cannot be determined

## Output
Queue state transformed according to Instance Q05's key-specific permutation rules for the executed branch type
