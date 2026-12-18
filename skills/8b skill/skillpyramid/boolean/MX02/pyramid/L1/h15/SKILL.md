---
name: mx-mx02-h15
description: |
  Determines email priority by delegating to the standardized condition-checking process for consistent urgency assessment
---

## Purpose
Evaluates email priority by delegating to the standardized condition-checking process to determine urgency.

## When to Use
- When determining the urgency of an email based on service failure, business impact, workaround availability, deadlines, executive involvement, or urgent requests.

## Inputs / Expected Context
- Facts a (service failure), b (business impact), c (no workaround), d (deadline), e (executive sender), f (urgent request)

## Workflow
1. [reuse skill: condition-priority-evaluation | when: email priority evaluation | provides: priority levels P0-P3]
2. Apply the priority level returned by the condition-priority-evaluation skill.

## Verification
- Confirm the priority level is derived from the standardized condition-checking process.
- Ensure no conditions are evaluated outside the shared logic.

## Constraints / Guardrails
- Delegates to the standardized condition-priority-evaluation skill for consistent priority determination.
- Preserves the original skill's intent while aligning with shared logic.

## Output
- Priority level P0, P1, P2, or P3 based on the first true condition from the shared evaluation framework.
