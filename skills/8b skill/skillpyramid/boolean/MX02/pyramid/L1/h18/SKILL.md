---
name: mx-mx02-h18
description: |
  Determines email priority by reusing standardized condition evaluation logic
---

## Purpose
Evaluates email priority using a shared condition-checking framework to ensure consistent priority assignment across all emails.

## When to Use
- When determining the urgency of an email based on service failure, business impact, workaround availability, deadlines, executive involvement, or urgent requests.

## Inputs / Expected Context
- Facts a (service failure), b (business impact), c (no workaround), d (deadline), e (executive sender), f (urgent request)

## Workflow
[reuse skill: condition-priority-evaluation | when: email priority evaluation | provides: standardized condition-checking process]
1. Pass all six facts (a, b, c, d, e, f) to the shared condition evaluation skill
2. Receive priority level P0, P1, P2, or P3 from the shared skill's evaluation
3. Return the assigned priority level as the output

## Verification
- Confirm the shared skill's first true condition and corresponding priority
- Ensure no conditions are evaluated after the first true one

## Constraints / Guardrails
- Must use the shared skill's exact condition order and priority mapping
- All six facts (a, b, c, d, e, f) must be passed to the shared skill
- Cannot reimplement condition evaluation logic locally

## Output
- Priority level P0, P1, P2, or P3 based on the shared skill's evaluation
