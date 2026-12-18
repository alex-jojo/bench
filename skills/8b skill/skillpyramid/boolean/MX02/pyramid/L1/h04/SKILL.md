---
name: mx-email-deadline-priority
description: |
  Determines priority for emails with explicitly stated deadlines by delegating to standardized condition evaluation
---

## Purpose
Identifies priority level for emails with deadlines using the standardized condition evaluation framework.

## When to Use
- When an email contains an explicitly stated deadline (d)
- When assessing urgency based on deadline proximity and business impact

## Inputs / Expected Context
- Facts a (service failure), b (business impact), c (no workaround), d (deadline), e (executive sender), f (urgent request)

## Workflow
[reuse skill: condition-priority-evaluation | when: email with deadline | provides: priority based on conditions]
When an email includes a stated deadline (d):
1. Confirm deadline (d) is explicitly stated in the email
2. Delegate to condition-priority-evaluation for priority determination

## Verification
- Confirm deadline (d) is explicitly stated in the email
- Validate priority aligns with shared condition evaluation logic
- Ensure no conditions are evaluated after the first true one

## Constraints / Guardrails
- Only applies to emails with explicitly stated deadlines
- Maintains order of condition evaluation from shared framework
- Does not override business impact (b) or service failure (a) when applicable

## Output
- Priority level P0, P1, P2, or P3 based on deadline urgency and shared evaluation rules
