---
name: mx-mx11-h03
description: |
  Determines priority based on executive sender or urgent request using shared component
---

# Email Priority Determination

## Purpose
Assigns priority based on executive sender or explicit urgent request using a shared component

## When to Use
- Email contains fact e (executive sender)
- Email contains fact f (explicit urgent request)

## Inputs / Expected Context
- Sender's role (e)
- Explicit urgency request (f)
- Email content for condition evaluation

## Workflow
1. Check if service failure (a) is true. If yes, assign priority based on a.
2. Check if customer's business is affected (b) is true. If yes, assign priority based on b.
3. Check if deadline (d) is true. If yes, assign priority based on d.
4. [reuse skill: executive-urgency-check | when: e or f | provides: P2 priority]
5. If no higher priority conditions (a, b, d) are met, use default P3

## Verification
- Confirm P2 priority when e or f is true
- Ensure P3 default when no conditions are met

## Constraints / Guardrails
- Only applicable when higher-priority conditions (a, b, d) are not met
- Does not override service failure (a) or customer impact (b) when they trigger higher conditions

## Output
Priority level P2 (if e or f), otherwise P3
