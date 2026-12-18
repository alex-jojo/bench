---
name: mx-mx09-h13
description: |
  Assign P2 priority for emails with deadlines or urgent requests, after checking for P0 conditions.
---

# Email Priority with Deadline or Urgent Request

## Purpose
Assign **P2** priority when an email contains a stated deadline (d) or an explicit urgent request (f), **after** verifying that P0 conditions (executive sender or service failure) do not apply.

## When to Use
- The email contains a deadline (d) or an explicit urgent request (f)
- P0 conditions (e or a) are not met

## Inputs / Expected Context
- Email content with deadline (d) or urgent request (f)
- Confirmed absence of P0 conditions (e or a)

## Workflow
1. [reuse skill: check-executive-or-service-failure | when: email contains e or a | provides: P0 priority]
2. If P0 is not triggered, check if the email contains a deadline (d) or an explicit urgent request (f). If true, assign **P2**.
3. If neither condition is met, use the default priority (P3).

## Verification
- Confirm no P0 conditions (e or a) are present in the email.
- Ensure **P2** is assigned when deadline (d) or urgent request (f) is detected.
- Validate default priority (P3) when neither condition applies.

## Constraints / Guardrails
- P0 conditions (e or a) take precedence over this rule.
- Only apply this rule when P0 conditions are explicitly not met.
- Does not override service failure (a) or executive sender (e) when both conditions are true.

## Output
- **P2** priority when deadline (d) or urgent request (f) is present and P0 conditions are not met.
