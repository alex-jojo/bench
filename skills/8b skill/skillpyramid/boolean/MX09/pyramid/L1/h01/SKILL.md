---
name: mx-mx09-h01
description: |
  Prioritize emails from executives (e) or service failures (a) by reusing the check-executive-or-service-failure skill.
---

# Executive or Service Failure to P0

## Purpose
Delegate to the check-executive-or-service-failure skill to determine P0 priority for emails from executives (e) or reporting service failures (a).

## When to Use
- The sender is an executive (e)
- A service failure (a) is explicitly reported

## Inputs / Expected Context
- Sender role (e)
- Email content indicating service failure (a)

## Workflow
1. [reuse skill: check-executive-or-service-failure | when: e or a | provides: P0 trigger]
2. If the reused skill returns **P0**, finalize priority as P0.
3. If neither condition is met, evaluate other priority factors (b, c, d, f) in order.

## Verification
- Confirm the reused skill's P0 assignment when e or a is true.
- Ensure fallback evaluation of other conditions when neither e nor a is present.

## Constraints / Guardrails
- This skill delegates to check-executive-or-service-failure for e or a.
- Maintains original precedence of e over other factors as per the instance's guidance.
- Does not override explicit deadlines (d) or urgent requests (f) when both conditions are true.

## Output
- **P0** priority when the sender is an executive (e) or a service failure (a) is reported.
- Fallback to other priority rules (b, c, d, f) if neither e nor a is present.
