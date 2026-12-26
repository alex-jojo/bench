---
name: mx-mx08-h13
description: |
  Determines email priority using shared condition evaluation logic
---

# Email Priority Evaluation

## Purpose
Determines the priority level (P0-P3) of an email by evaluating service failure, customer impact, deadlines, executive senders, and urgent requests using shared condition logic.

## When to Use
- When assessing email priority based on service status, customer impact, deadlines, or executive involvement.

## Inputs / Expected Context
- Email content containing facts about service failure (a), customer impact (b), no workaround (c), deadline (d), executive sender (e), and urgent request (f)

## Workflow
[reuse skill: evaluate-priority-conditions | when: email priority evaluation | provides: condition-based priority]

## Verification
- Confirm priority matches the first true condition in the ordered evaluation hierarchy
- Validate default P3 when all conditions are false

## Constraints / Guardrails
- Conditions must follow strict evaluation order
- Executive (e) and urgent (f) flags only influence priority if earlier conditions are false
- Deadlines (d) are secondary to service failures (a) and customer impact (b)

## Output
- Priority level: P0, P1, P2, or P3 based on condition evaluation
