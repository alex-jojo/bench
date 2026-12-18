---
name: mx-mx11-h07
description: |
  Determines priority based on executive sender or urgent request, delegating to reusable component
---

# Email Priority Determination

## Purpose
Assigns priority levels based on email content, delegating executive urgency checks to a reusable component.

## When to Use
- Email contains fact e (executive sender)
- Email contains fact f (explicit urgent request)
- Other priority conditions are not met

## Inputs / Expected Context
- Sender's role (e)
- Explicit urgency request (f)
- Deadline (d)
- Service failure (a)
- Customer impact (b)
- Workaround availability (c)

## Workflow
1. [reuse skill: executive-urgency-check | when: e or f | provides: P2 priority]
2. If executive urgency is confirmed (P2), assign P2 priority
3. If no urgency detected, check for (a OR b OR c) AND (d OR e OR f)
4. If condition met, assign P0
5. Otherwise, evaluate remaining conditions for P1 or P3

## Verification
- Confirm P2 is assigned when e or f is true
- Ensure P0 is assigned when (a OR b OR c) AND (d OR e OR f)
- Validate P1/P3 assignment for other scenarios

## Constraints / Guardrails
- Only applicable when higher-priority conditions (a, b, d) are not met
- Does not override service failure (a) or customer impact (b) when they trigger higher conditions
- Requires proper context for all condition checks

## Output
Priority level P0, P1, P2, or P3
