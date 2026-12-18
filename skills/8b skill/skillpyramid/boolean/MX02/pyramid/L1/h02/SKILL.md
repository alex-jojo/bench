---
name: mx-mx02-h02
description: |
  Determines email priority using shared condition evaluation logic
---

## Purpose
Evaluates email priority by delegating condition checks to a standardized reusable skill.

## When to Use
- When determining the urgency of an email based on service failure, business impact, workaround availability, deadlines, executive involvement, or urgent requests.

## Inputs / Expected Context
- Facts a (service failure), b (business impact), c (no workaround), d (deadline), e (executive sender), f (urgent request)

## Workflow
1. [reuse skill: condition-priority-evaluation | when: email priority evaluation | provides: standardized condition checking]
2. Return the priority level from the shared evaluation logic

## Verification
- Confirm the priority level returned matches the first true condition's priority from the shared skill
- Ensure conditions are evaluated in the specified order through the shared skill's workflow

## Constraints / Guardrails
- Must use the exact condition evaluation order defined in the shared skill
- All six facts (a, b, c, d, e, f) must be passed to the shared skill for evaluation
- Cannot override or modify the shared skill's priority mapping logic

## Output
- Priority level P0, P1, P2, or P3 based on the first true condition from the shared evaluation
