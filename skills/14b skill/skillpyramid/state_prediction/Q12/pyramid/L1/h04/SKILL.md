---
name: state-prediction-q12-h04
description: |
  Skill for Instance Q12 with card-position-rearrangement delegation
---

# Instance Q12 with Card Position Rearrangement

## Purpose
Execute key-press actions for Instance Q12 by delegating card position rearrangement to a shared atomic operation.

## When to Use
When processing trajectory H04 for Instance Q12, specifically when key presses (K1, K2, K3) require rearranging card positions based on inspected color distribution.

## Inputs / Expected Context
- Current queue of six distinct cards
- Key press (K1, K2, or K3) with associated inspection color (B, G, or R)
- Observed card positions for the inspected color

## Workflow
1. [reuse skill: card-position-rearrangement | when: key press with inspected color distribution | provides: card position modification]
2. Apply the result of the rearrangement to update the queue state according to the specific rules defined for Instance Q12.

## Verification
- Confirm the key press and inspection color match the expected context.
- Validate that the card-position-rearrangement skill correctly identifies the branch type and applies the rule for Instance Q12.

## Constraints / Guardrails
- Only applicable to trajectory H04 of Instance Q12.
- Relies on the accuracy of the card-position-rearrangement skill for branch type determination and rule application.
- Unresolved cases (e.g., K2-G SPLIT, K3-R SPLIT) remain untested and require further validation.

## Output
A modified queue state reflecting the card position rearrangement specific to Instance Q12's rules.
