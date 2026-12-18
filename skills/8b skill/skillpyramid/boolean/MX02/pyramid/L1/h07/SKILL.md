---
name: mx-mx02-h07
description: |
  Determines priority using shared condition evaluation logic
---

## Purpose
Assigns email priority by leveraging the standardized condition-checking process from condition-priority-evaluation.

## When to Use
- When evaluating email urgency based on service failure, business impact, deadlines, or executive involvement.

## Inputs / Expected Context
- Facts a (service failure), b (business impact), c (no workaround), d (deadline), e (executive sender), f (urgent request)

## Workflow
1. [reuse skill: condition-priority-evaluation | when: any condition | provides: priority level]
2. Apply the priority level returned by condition-priority-evaluation

## Verification
- Confirm the shared condition-checking process returns the correct priority
- Ensure no conditions are evaluated after the first true one

## Constraints / Guardrails
- Must use condition-priority-evaluation for all priority determinations
- All six facts (a, b, c, d, e, f) must be passed to the shared skill

## Output
- Priority level P0, P1, P2, or P3 based on the first true condition from condition-priority-evaluation
