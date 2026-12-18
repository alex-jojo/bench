---
name: executive-or-service-failure-p0
description: |
  Assign P0 priority when the email is from an executive (e) or reports a service failure (a).
---

# Executive or Service Failure to P0

## Purpose
Assign **P0** priority when the email is from an executive (e) or reports a service failure (a).

## When to Use
- The sender is an executive (e)
- A service failure (a) is explicitly reported

## Inputs / Expected Context
- Sender role (e)
- Email content indicating service failure (a)

## Workflow
1. [reuse skill: check-executive-or-service-failure | when: e or a | provides: P0 priority check]
2. If the check returns **true**, assign **P0**.
3. If the check returns **false**, proceed to evaluate other conditions or use the default priority.

## Verification
- Confirm the sender's executive status (e) or service failure (a) in the email content.
- Ensure **P0** is assigned when the check returns **true**.

## Constraints / Guardrails
- This condition takes precedence over other priority rules (b, c, d, f).
- Does not override explicit deadlines (d) or urgent requests (f) when both conditions are true.

## Output
- **P0** priority when the sender is an executive (e) or a service failure (a) is reported.
