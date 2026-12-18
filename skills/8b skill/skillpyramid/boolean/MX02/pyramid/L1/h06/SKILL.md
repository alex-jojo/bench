---
name: mx-mx02-h06
description: |
  Determines email priority by reusing the standardized condition evaluation logic
---

## Purpose
Evaluates email priority by reusing the standardized condition-checking process to determine urgency based on service failure, business impact, workaround availability, deadlines, executive involvement, or urgent requests.

## When to Use
- When determining the urgency of an email based on predefined conditions and priority mapping.

## Inputs / Expected Context
- Facts a (service failure), b (business impact), c (no workaround), d (deadline), e (executive sender), f (urgent request)

## Workflow
[reuse skill: condition-priority-evaluation | when: email priority evaluation | provides: standardized condition-checking process]
1. Invoke the condition-priority-evaluation skill to determine priority based on the first true condition.
2. Return the calculated priority level from the shared logic.

## Verification
- Confirm the condition-priority-evaluation skill is invoked and its output is returned directly.
- Ensure no additional condition logic is implemented locally.

## Constraints / Guardrails
- Must delegate all condition evaluation to the shared skill.
- Preserve the required input facts for the shared logic.

## Output
- Priority level P0, P1, P2, or P3 based on the shared condition-checking process.
