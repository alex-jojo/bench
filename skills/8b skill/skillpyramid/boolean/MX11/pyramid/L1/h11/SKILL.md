---
name: mx-email-priority-check
description: |
  Determines email priority using executive urgency logic and fallback conditions
---

# Email Priority Determination

## Purpose
Assigns email priority based on urgency factors and service impact, using reusable executive urgency logic

## When to Use
- Emails requiring priority classification
- Scenarios with executive involvement or urgent requests

## Inputs / Expected Context
- Email content analysis results
- Sender role identification
- Urgency request detection

## Workflow
1. [reuse skill: executive-urgency-check | when: e or f | provides: P2 priority]
2. If above returns P2, finalize priority as P2
3. Else check if service failure (a) and customer impact (b) with no workaround (c)
4. If a AND b AND c, assign P0
5. Else check for stated deadline (d) - if true, assign P1
6. Else default to P3

## Verification
- Confirm P2 when e or f is true
- Validate P0 for critical service failures
- Ensure P1 for deadline-bound requests
- Default to P3 for non-urgent, non-critical emails

## Constraints / Guardrails
- Executive urgency takes precedence over other factors
- Service failure conditions must all be true for P0
- Deadline alone only triggers P1 without other factors
- Maintains original condition evaluation order

## Output
Priority level (P0-P3) based on email characteristics
