---
name: mx-mx09-h12
description: |
  Prioritize emails with executive senders or service failures to P0 using a reusable condition.
---

# Email Priority Determination

## Purpose
Determine email priority using a reusable condition that checks for executive senders (e) or service failures (a) to assign **P0** priority.

## When to Use
- The email contains an executive sender (e)
- The email reports a service failure (a)

## Inputs / Expected Context
- Sender role (e)
- Email content indicating service failure (a)
- Additional conditions (c, d, f) for secondary evaluation

## Workflow
1. [reuse skill: check-executive-or-service-failure | when: e or a | provides: P0 priority]
2. If the above condition is met, assign **P0** priority.
3. If not, evaluate other conditions in order: 
   - Check if **c (no workaround)** is true → assign **P0**.
   - Check if **d (deadline)** is specified → assign **P1**.
   - Check if **f (urgent request)** is present → assign **P1**.
4. If none apply, use default **P3**.

## Verification
- Confirm **e** (executive sender) or **a** (service failure) in the email content.
- Ensure **P0** is assigned when either condition is true.
- Validate secondary conditions (c, d, f) are evaluated correctly if the first condition fails.

## Constraints / Guardrails
- The **e** or **a** condition takes precedence over other priority rules (b, c, d, f).
- Does not override explicit deadlines (d) or urgent requests (f) when both conditions are true.
- Preserves the original workflow for cases where **e** or **a** is not present.

## Output
- **P0** priority when **e** (executive sender) or **a** (service failure) is true.
- **P1** or **P2** if secondary conditions apply.
- **P3** as default if no conditions are met.
