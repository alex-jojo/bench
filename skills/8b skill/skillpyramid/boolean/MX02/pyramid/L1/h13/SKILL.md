---
name: mx-mx02-h13
description: |
  Skill Induction with priority evaluation via reusable condition logic
---

## Purpose
Evaluates email priority by delegating condition checks to a standardized reusable skill.

## When to Use
- When determining the urgency of an email based on service failure, business impact, workaround availability, deadlines, executive involvement, or urgent requests.

## Inputs / Expected Context
- Facts a (service failure), b (business impact), c (no workaround), d (deadline), e (executive sender), f (urgent request)

## Workflow
1. Establish email conditions (a, b, c, d, e, f) from observations
2. [reuse skill: condition-priority-evaluation | when: email conditions are established | provides: priority level P0-P3]
3. Return the computed priority level from the shared evaluation logic

## Verification
- Confirm the priority level is determined by the standardized condition-checking process
- Ensure conditions are evaluated in the specified order through the shared skill

## Constraints / Guardrails
- Must provide all six facts (a, b, c, d, e, f) for accurate evaluation
- Cannot override the priority mapping defined in the shared skill

## Output
- Priority level P0, P1, P2, or P3 based on the first true condition
