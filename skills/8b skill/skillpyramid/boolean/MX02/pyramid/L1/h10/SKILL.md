---
name: mx-mx02-h10
description: |
  Determines email priority by reusing standardized condition evaluation logic
---

## Purpose
Evaluates email priority by delegating condition checks to a shared skill that implements the standardized condition evaluation framework.

## When to Use
- When determining the urgency of an email based on service failure, business impact, workaround availability, deadlines, executive involvement, or urgent requests.

## Inputs / Expected Context
- Facts a (service failure), b (business impact), c (no workaround), d (deadline), e (executive sender), f (urgent request)

## Workflow
[reuse skill: condition-priority-evaluation | when: email priority evaluation | provides: standardized condition-checking]
1. Pass all six facts (a, b, c, d, e, f) to the shared condition evaluation skill
2. Return the priority level output from the shared skill

## Verification
- Confirm the shared skill's conditions are evaluated in sequence
- Validate that the correct priority is assigned based on the first true condition

## Constraints / Guardrails
- Must use the exact shared skill implementation
- Cannot modify the condition evaluation order or logic
- All six facts (a, b, c, d, e, f) must be passed as inputs

## Output
- Priority level P0, P1, P2, or P3 based on the first true condition
