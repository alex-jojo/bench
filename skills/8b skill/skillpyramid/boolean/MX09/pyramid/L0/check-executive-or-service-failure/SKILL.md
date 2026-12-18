---
name: check-executive-or-service-failure
description: |
  Determine P0 priority based on executive sender (e) or service failure (a)
---

# Check Executive or Service Failure for P0

## Purpose
Identify **P0** priority when the email is from an executive (e) or reports a service failure (a).

## When to Use
- The sender is an executive (e)
- A service failure (a) is explicitly reported

## Inputs / Expected Context
- Sender role (e)
- Email content indicating service failure (a)

## Workflow
1. Check if the sender is an executive (e). If true, return **P0**.
2. If the sender is not an executive, check if the email reports a service failure (a). If true, return **P0**.
3. If neither condition is met, return false.

## Verification
- Confirm executive status (e) or service failure (a) in the email content.
- Ensure **P0** is returned when either condition is true.

## Constraints / Guardrails
- This condition takes precedence over other priority rules (b, c, d, f).
- Does not override explicit deadlines (d) or urgent requests (f) when both conditions are true.

## Output
- **P0** priority when the sender is an executive (e) or a service failure (a) is reported.
- False if neither condition is met.
