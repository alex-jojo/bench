---
name: mx-mx02-h03
description: |
  Determines email priority by delegating to the standardized condition-checking process
---

## Purpose
Evaluates email priority by delegating to the standardized condition-checking process.

## When to Use
- When determining the urgency of an email based on service failure, business impact, workaround availability, deadlines, executive involvement, or urgent requests.

## Inputs / Expected Context
- Facts a (service failure), b (business impact), c (no workaround), d (deadline), e (executive sender), f (urgent request)

## Workflow
[reuse skill: condition-priority-evaluation | when: email priority evaluation | provides: priority based on conditions]

## Verification
- Confirm the standardized condition-checking process is applied.
- Ensure the first true condition from the shared skill's logic determines the priority.

## Constraints / Guardrails
- Delegates to the standardized condition-checking process.
- Preserves all six facts (a, b, c, d, e, f) as inputs.

## Output
- Priority level P0, P1, P2, or P3 based on the first true condition from the shared logic.
