---
name: mx-mx09-h06
description: |
  Determine priority based on service failure, deadlines, and executive sender status using reusable conditions.
---

# Priority Determination for MX-mx09-h06

## Purpose
Assign priority based on service failure, deadlines, and executive sender status using reusable conditions.

## When to Use
- Emails requiring priority classification based on service failure, deadlines, or executive involvement

## Inputs / Expected Context
- Sender role (e)
- Email content indicating service failure (a)
- Stated deadlines (d)
- Workarounds availability (c)
- Urgent requests (f)

## Workflow
1. [reuse skill: check-executive-or-service-failure | when: e or a | provides: P0 trigger]
   - If P0 is triggered by executive sender (e) or service failure (a), assign **P0**.
2. If no P0 trigger, evaluate remaining conditions in order:
   - **No workaround or deadline (c OR d)** → P1
   - **Executive involvement or urgent request (e OR f)** → P2
   - Default: P3

## Verification
- Confirm P0 assignment when executive sender (e) or service failure (a) is detected.
- Validate P1 for no workaround (c) or deadline (d) when P0 conditions are false.
- Ensure P2 for executive/urgent (e/f) when prior conditions are false.

## Constraints / Guardrails
- P0 takes precedence over all other conditions (b, c, d, f).
- Does not override explicit deadlines (d) or urgent requests (f) when both conditions are true.
- Maintains original priority logic for non-P0 cases.

## Output
- **P0** if executive sender (e) or service failure (a) is confirmed.
- **P1** if no workaround (c) or deadline (d) exists.
- **P2** if executive/urgent (e/f) applies.
- **P3** as default when no conditions apply.
