---
name: mx-mx02-h01
description: |
  Handles executive sender (e) priority scenarios by delegating condition evaluation to a shared logic skill
---

## Purpose
Handles executive sender (e) priority scenarios by delegating condition evaluation to a shared logic skill, with specific handling for standalone e cases.

## When to Use
- When the sender is an executive (e) and no other conditions (a, b, c, d, f) are met
- When evaluating priority for emails with executive senders and potential deadlines

## Inputs / Expected Context
- Facts a (service failure), b (business impact), c (no workaround), d (deadline), e (executive sender), f (urgent request)
- Observation H01: Sender is executive (e), all other conditions (a, b, c, d, f) are false

## Workflow
1. [reuse skill: condition-priority-evaluation | when: e and no other conditions | provides: standardized priority logic]
2. If deadline (d) co-occurs with e, condition 1 (d AND e) overrides to P0

## Verification
- Confirm condition-priority-evaluation returns P2 for standalone e cases
- Validate P0 override when d and e co-occur
- Ensure no conditions are evaluated after the first true one

## Constraints / Guardrails
- Must use condition-priority-evaluation for all condition checks
- Cannot override shared logic without explicit deadline (d) co-occurrence
- Preserves original H01 observation pattern while delegating evaluation

## Output
- Priority level P0, P1, P2, or P3 based on condition-priority-evaluation results
