---
name: mx-mx02-h12
description: |
  Determines email priority by delegating to standardized condition-checking logic
---

## Purpose
Evaluates email priority by delegating to a shared condition-checking process.

## When to Use
- When determining the urgency of an email based on service failure, business impact, workaround availability, deadlines, executive involvement, or urgent requests.

## Inputs / Expected Context
- Facts a (service failure), b (business impact), c (no workaround), d (deadline), e (executive sender), f (urgent request)

## Workflow
[reuse skill: condition-priority-evaluation | when: email priority evaluation | provides: standardized condition-checking]

## Verification
- Confirm the shared skill correctly identifies the first true condition and applies its corresponding priority.
- Ensure all six facts (a, b, c, d, e, f) are used exactly once across conditions.

## Constraints / Guardrails
- Conditions must be evaluated in the order defined by the shared skill.
- No local condition logic may override the shared skill's priority mapping.

## Output
- Priority level P0, P1, P2, or P3 based on the first true condition from the shared skill.
