---
name: mx-mx10-h04
description: |
  Prioritizes emails with service failures (a) or deadlines (d) using the shared condition-evaluation logic.
---

# Email Priority with Deadline or Service Failure

## Purpose
Assigns P0 priority to emails reporting service failures (a) or containing deadlines (d) using the shared condition-evaluation framework.

## When to Use
- When an email reports a service failure (a)
- When an email includes a stated deadline (d)
- When the email's urgency depends on structured condition evaluation

## Inputs / Expected Context
- Email content with potential conditions (a, b, c, d, e, f)
- Priority levels (P0-P3) as defined by policy

## Workflow
[reuse skill: condition-evaluation-for-priority-assignment | when: (a OR d) is true | provides: structured condition-checking logic]
1. Trigger the shared condition-evaluation skill when service failure (a) or deadline (d) is detected
2. The shared logic evaluates conditions in order: a → b → c → d → e → f
3. Priority is determined by the first true condition in the evaluation sequence

## Verification
- Confirm priority aligns with shared condition-evaluation logic
- Validate that deadlines (d) trigger P1 only when earlier conditions (a, b, c) are false

## Constraints / Guardrails
- Must use the shared condition-evaluation skill for all priority determinations
- Cannot implement local condition-checking logic
- Deadline (d) only overrides if service failure (a) is false

## Output
- Priority level (P0, P1, P2, or P3) based on shared condition evaluation
