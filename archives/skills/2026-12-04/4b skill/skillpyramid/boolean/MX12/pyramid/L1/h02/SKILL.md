---
name: MX-mx12-h02
description: |
  Evaluates email priority using a standardized logic to handle deadlines and no-workaround scenarios.
---

# MX-mx12-h02: Email Priority Evaluation

## Purpose
Determine email priority by evaluating conditions in order: service failure, customer impact with no workaround, deadline with executive urgency, and default to P3.

## When to Use
- Emails with service failures, customer business impacts, or deadlines
- Cases where no workaround is available and a deadline is explicitly stated

## Inputs / Expected Context
- a: Service failure flag (true/false)
- b: Customer business impact (true/false)
- c: No workaround available (true/false)
- d: Deadline specified (true/false)
- e: Sender is executive (true/false)
- f: Urgent action requested (true/false)

## Workflow
1. [reuse skill: determine-email-priority | when: a, b, c, d, e, f | provides: priority evaluation]
2. The skill evaluates conditions in order: a → b AND c → d AND e AND f → default P3
3. Priority is assigned based on the first true condition, with deadlines overriding no-workaround in cases of conflict

## Verification
- Confirm conditions are evaluated in strict order
- Validate priority matches the first true condition
- Ensure deadline (d) overrides no-workaround (c) when both are true

## Constraints / Guardrails
- Conditions must be checked in the specified order
- Deadline (d) and executive (e) must both be true for condition 3
- Urgent request (f) alone does not override other conditions
- Default applies only when all conditions are false

## Output
Priority level (P0, P1, P2, or P3) based on first true condition
