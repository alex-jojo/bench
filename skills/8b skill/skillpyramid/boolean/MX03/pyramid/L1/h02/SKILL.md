---
name: mx-email-priority-assessment
description: |
  Determines email priority by delegating to condition-evaluation-priority skill
---

# Email Priority Assessment

## Purpose
Identifies email urgency by evaluating service failures, customer impact, deadlines, and urgent requests through a shared condition-evaluation framework.

## When to Use
When analyzing email urgency based on service failure (a), customer impact (b), no workaround (c), deadlines (d), executive senders (e), or urgent requests (f).

## Inputs / Expected Context
- a: Service failure reported in email
- b: Customer business affected
- c: No workaround available
- d: Stated deadline for action
- e: Sender is executive
- f: Explicit urgent/immediate request

## Workflow
[reuse skill: condition-evaluation-priority | when: conditions are evaluated | provides: priority mapping]

## Verification
Confirm priority aligns with condition-evaluation-priority's logic. Validate that P0-P3 mapping follows the documented evaluation order.

## Constraints / Guardrails
- Must use the shared condition-evaluation-priority skill for priority determination
- Cannot override or modify the evaluation order or priority mapping
- Requires all six conditions (a-f) to be explicitly evaluated as inputs

## Output
Priority level (P0, P1, P2, or P3) based on the first true condition in the evaluation order
