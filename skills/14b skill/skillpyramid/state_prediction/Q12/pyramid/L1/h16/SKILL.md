---
name: state-prediction-q12-h16
description: |
  Provisional Skill for Instance Q12 with card-position-rearrangement reuse
---

# Provisional Skill for Instance Q12

## Purpose
Apply key-specific card position rearrangements using the shared card-position-rearrangement mechanism for Q12 instance.

## When to Use
When executing actions for Q12 instance where key presses (K1, K2, K3) require position rearrangements based on inspected color distribution (BOTH_LEFT, BOTH_RIGHT, SPLIT).

## Inputs / Expected Context
- Current queue of six distinct cards
- Inspection color assigned to the pressed key (K1: B, K2: G, K3: R)
- Positions of the two cards of the inspected color

## Workflow
1. Identify the two cards of the inspected color in the queue.
2. Determine the branch type (BOTH_LEFT, BOTH_RIGHT, SPLIT) based on their positions.
3. [reuse skill: card-position-rearrangement | when: key and branch type | provides: position rearrangement]

## Verification
- Confirm branch type matches inspected color card positions.
- Validate the shared card-position-rearrangement skill correctly applies the Q12-specific rule for the key and branch type.

## Constraints / Guardrails
- Only applicable when exactly two cards of the inspected color exist.
- Uncertainty remains for K1 SPLIT behavior beyond observed patterns.

## Output
A new queue state with cards rearranged according to Q12-specific rules applied through the card-position-rearrangement skill.
