---
name: email-priority-determination
description: |
  Evaluates three key conditions in sequence to determine email priority: service failure, customer impact, and workaround availability. Default priority is P3 if none of the conditions are met.
---

# Email Priority Determination

## Purpose
Assess the urgency of an email based on service failure, customer impact, and workaround availability in a strict evaluation order.

## When to Use
- Emails reporting service failure (a)
- Emails affecting customer business (b)
- Emails with no available workaround (c)
- Default priority (P3) when none of the above apply

## Inputs / Expected Context
- a = Service failure reported
- b = Customer business affected
- c = No workaround available
- d = Deadline for completion
- e = Sender is an executive
- f = Explicit urgent request

## Workflow
1. **Service Failure Check**: If `a` is true, assign **P0** (highest priority).
2. **Customer Impact Check**: If `a` is false but `b` is true, assign **P1**.
3. **Workaround Availability Check**: If `a` and `b` are false but `c` is true, assign **P2**.
4. **Default**: If none of the above conditions are true, assign **P3** (lowest priority).

## Verification
- Confirm the email contains the relevant facts (a, b, c, d, e, f) as described.
- Validate the priority level matches the evaluation order and conditions.

## Constraints / Guardrails
- Conditions are evaluated in strict sequence (a → b → c → default).
- Other factors (d, e, f) are not part of the primary evaluation but may influence the default priority.
- The default (P3) applies only when none of a, b, c are true.

## Output
- **P0**: Service failure reported
- **P1**: Customer business affected (no service failure)
- **P2**: No workaround available (no service failure or customer impact)
- **P3**: Default priority (no service failure, no customer impact, no workaround)
