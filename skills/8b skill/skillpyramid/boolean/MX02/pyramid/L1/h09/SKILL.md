---
name: mx-mx02-h09
description: |
  Evaluates email priority using standardized condition-checking logic from condition-priority-evaluation
---

## Purpose
Determines email priority by leveraging the standardized condition-checking framework from condition-priority-evaluation.

## When to Use
- When assessing email urgency based on service failure, business impact, workaround availability, deadlines, executive involvement, or urgent requests.

## Inputs / Expected Context
- Facts a (service failure), b (business impact), c (no workaround), d (deadline), e (executive sender), f (urgent request)

## Workflow
1. [reuse skill: condition-priority-evaluation | when: email priority evaluation | provides: standardized condition-checking]
2. Apply the returned priority level (P0-P3) to the email classification

## Verification
- Confirm the priority level matches the first true condition from condition-priority-evaluation
- Ensure no local condition checks are performed after delegating to the shared skill

## Constraints / Guardrails
- Must use the exact condition-priority-evaluation skill for priority determination
- Cannot implement condition checks independently
- Preserves the original skill's task-specific context while delegating logic

## Output
- Priority level P0, P1, P2, or P3 based on the standardized condition-checking process
