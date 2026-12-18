---
name: mx-mx09-h11
description: |
  Determine email priority using executive sender or service failure as P0 trigger
---

# Email Priority Determination

## Purpose
Assign priority based on executive sender (e) or service failure (a) using a reusable P0 trigger.

## When to Use
- Emails requiring priority assessment based on sender status or service issues
- When executive status or service failure needs immediate attention

## Inputs / Expected Context
- Sender role (e)
- Email content indicating service failure (a)
- Other priority factors (b, c, d, f)

## Workflow
1. [reuse skill: check-executive-or-service-failure | when: e or a | provides: P0]
2. If P0 is assigned, finalize priority
3. Else, check if customer's business is affected (b) and no workaround exists (c) → P1
4. Else, check for deadline (d) or urgent request (f) → P2
5. Else, use default priority (P3)

## Verification
- Confirm executive status (e) or service failure (a) in email content
- Validate P0 assignment when either condition is true
- Ensure other conditions are evaluated only when P0 is not triggered

## Constraints / Guardrails
- P0 takes precedence over other conditions when triggered
- Maintains original priority logic for non-P0 cases
- Does not override explicit deadlines (d) or urgent requests (f) when both conditions are true

## Output
- P0 when executive sender (e) or service failure (a) is present
- P1 for business impact with no workaround
- P2 for deadlines or urgent requests
- P3 as default when no conditions apply
