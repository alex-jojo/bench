---
name: mx-mx10-h13
description: |
  Assigns priority for service failures with customer impact when a workaround exists, delegating to condition-evaluation logic.
---

# MX-mx10-h13: Service Failure with Workaround Priority

## Purpose
Assigns **P1** priority to emails reporting service failures (a) and customer impact (b) when a workaround exists (c is false), using standardized condition evaluation.

## When to Use
- When assessing emails with service failure (a) and customer impact (b) with available workaround (c is false)
- When prioritizing emails according to organizational policies with specific conditions

## Inputs / Expected Context
- Email content with conditions (a, b, c)
- Priority levels (P0-P3) as defined by policy

## Workflow
1. Check if the email reports a service failure (a), customer business impact (b), and has an available workaround (c is false).
2. [reuse skill: condition-evaluation-for-priority-assignment | when: a and b and not c | provides: structured priority logic]
3. If conditions match, use the evaluated priority from the shared logic.

## Verification
- Confirm P1 is assigned when a, b are true and c is false
- Validate delegation to condition-evaluation logic for consistent priority determination

## Constraints / Guardrails
- Only applicable when a, b are true and c is false
- Overrides only when conditions explicitly match the pattern
- Maintains strict condition evaluation order from the shared skill

## Output
- Priority level (P1) for service failures with customer impact and available workaround
