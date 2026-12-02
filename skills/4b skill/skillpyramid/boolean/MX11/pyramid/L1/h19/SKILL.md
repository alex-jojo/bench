---
name: MX-mx11-h19
description: |
  Determines email priority based on service failure, customer impact, workaround availability, deadlines, executive sender, and urgent requests.
---

# MX-mx11-h19

## Purpose
Determine email priority based on service failure, customer impact, workaround availability, deadlines, executive sender, and urgent requests.

## When to Use
- Email contains a stated deadline (d)
- Sender is an executive (e)
- Sender explicitly requests urgent action (f)
- Customer's business is affected (b)
- Workaround is unavailable (c)
- Service is failing (a)

## Inputs / Expected Context
- a: boolean (service failure)
- b: boolean (customer impact)
- c: boolean (workaround)
- d: boolean (deadline)
- e: boolean (executive sender)
- f: boolean (urgent request)

## Workflow
1. [reuse skill: executive-urgent-priority-override | when: e and f true, a, b, c, d false | provides: P2]
2. If step 1 is not met, check if d, e, or f are true:
   - If any is true, set priority to P0 (deadline), P1 (executive), or P2 (urgent request)
3. If none of the above, check if b or c are true:
   - If either is true, set priority to P1 (customer impact) or P2 (workaround)
4. If none of the above, default to P3.

## Verification
- Confirm e and f are true and a, b, c, d are false
- Validate d, e, or f are true
- Ensure b or c are true
- Confirm priority is set correctly based on conditions

## Constraints / Guardrails
- Only applies when a, b, c, d are false and e and f are true
- Does not override other priority conditions
- Preserves original priority rules for other scenarios

## Output
Priority level (P0, P1, P2, or P3) based on email content and sender details
