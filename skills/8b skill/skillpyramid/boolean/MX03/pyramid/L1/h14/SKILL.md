---
name: mx-mx03-h14
description: |
  Prioritizes emails with stated deadlines when senders are not executives by delegating to condition-evaluation-priority
---

# Email Deadline Priority

## Purpose
Assigns P1 priority to emails with stated deadlines (d) when senders are not executives (e false), using shared condition evaluation logic.

## When to Use
When evaluating emails with explicit deadlines but no executive senders or urgent requests.

## Inputs / Expected Context
- d (deadline present)
- e (sender is not an executive)
- f (no urgent request)

## Workflow
[reuse skill: condition-evaluation-priority | when: email contains deadline | provides: priority level]
- Pass inputs d=true, e=false, f=false to the shared condition-evaluation-priority skill
- Output priority level from the shared skill (guaranteed P1 per policy)

## Verification
Confirm priority is P1 when deadline (d) is true, executive status (e) is false, and urgent request (f) is false.

## Constraints / Guardrails
- Only applicable when d=true, e=false, and f=false
- Relies on condition-evaluation-priority for core logic
- Deadline proximity does not override stated deadline condition
