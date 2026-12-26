---
name: card-position-rearrangement
description: |
  Reorganize card positions based on key-color inspection and branch type
---

# Card Position Rearrangement

## Purpose
Determine the branch type (BOTH_LEFT, BOTH_RIGHT, SPLIT) for the inspected color and apply the corresponding rearrangement rule defined for the key.

## When to Use
When a key (K1, K2, K3) is pressed and the queue contains two cards of the inspected color (B, G, R). The branch type is determined by the positions of these two cards.

## Inputs / Expected Context
- Current queue of six distinct cards
- Inspection color assigned to the pressed key (K1: B, K2: G, K3: R)
- Positions of the two cards of the inspected color

## Workflow
1. [reuse skill: card-position-rearrangement | when: branch type determination needed | provides: branch type and key-specific rearrangement pattern]
2. Apply the specific rearrangement rule for the key and branch type as defined in the source skill.

## Verification
- Confirm the branch type matches the positions of the inspected color cards.
- Ensure the rearrangement rule for the key and branch is correctly applied as per the source skill's defined pattern.

## Constraints / Guardrails
- Only applicable when exactly two cards of the inspected color exist in the queue.
- Does not handle cases where the inspected color has fewer or more than two cards.
- Branch type determination must be accurate to avoid incorrect rearrangement.

## Output
A new queue state with cards rearranged according to the key's rule for the determined branch type.
