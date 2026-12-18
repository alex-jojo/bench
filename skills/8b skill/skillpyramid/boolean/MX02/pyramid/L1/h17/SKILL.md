---
name: mx-email-priority
description: |
  Determines email priority by leveraging shared condition-checking logic to assign P0-P3 based on service failure, business impact, deadlines, and urgency.
---

## Purpose
Evaluates email priority by leveraging shared condition-checking logic to assign P0-P3 based on service failure, business impact, deadlines, and urgency.

## When to Use
- When determining email priority based on standardized conditions across multiple email handling workflows.

## Inputs / Expected Context
- Facts a (service failure), b (business impact), c (no workaround), d (deadline), e (executive sender), f (urgent request)

## Workflow
[reuse skill: condition-priority-evaluation | when: email priority evaluation | provides: standardized condition checking]

## Verification
- Confirm the shared condition-checking process is correctly invoked with all six facts (a, b, c, d, e, f).
- Ensure the first true condition's priority is applied as expected.

## Constraints / Guardrails
- Must use the exact condition order and fact mapping defined in the shared skill.
- Cannot modify the condition evaluation logic in this skill.

## Output
- Priority level P0, P1, P2, or P3 based on the first true condition from the shared evaluation logic.
