---
name: mx-mx03-h20
description: |
  Determines email priority by reusing the shared condition evaluation logic. Triggers the condition-evaluation-priority skill when an email reports a service failure (a) and includes a deadline (d).
---

# Email Priority with Deadline

## Purpose
Assigns priority levels (P0-P3) to emails that report service failures with stated deadlines, using the shared condition evaluation framework.

## When to Use
When evaluating emails that report service failures (a) and include deadlines (d), regardless of customer impact (b).

## Inputs / Expected Context
- a (service failure)
- d (deadline)
- Other condition flags (b, c, e, f) as needed

## Workflow
[reuse skill: condition-evaluation-priority | when: (a AND d) | provides: priority based on condition order]

## Verification
Confirm priority aligns with the shared evaluation logic. P0 should be assigned when a is true, overriding other factors.

## Constraints / Guardrails
- Only applicable when a service failure (a) and deadline (d) are explicitly reported.
- Relies on the condition-evaluation-priority skill's strict condition order.

## Output
Priority level (P0, P1, P2, or P3) based on the shared condition evaluation framework.
