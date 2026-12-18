---
name: mx-email-priority-check
description: |
  Detects executive sender (e) or urgent request (f) and assigns P2 priority
---

# Email Priority Check

## Purpose
Identifies P2 priority when the sender is an executive (e) or explicitly requests urgent action (f).

## When to Use
- Email contains fact e (executive sender)
- Email contains fact f (explicit urgent request)

## Inputs / Expected Context
- Sender's role (e)
- Explicit urgency request (f)

## Workflow
1. [reuse skill: executive-urgency-check | when: e or f | provides: P2 priority]
2. If executive urgency detected (P2), assign P2

## Verification
- Confirm priority is P2 when e or f is true
- Ensure no higher-priority conditions (a, b, d) override

## Constraints / Guardrails
- Only applicable when higher-priority conditions (a, b, d) are not met
- Does not override service failure (a) or customer impact (b) when they trigger higher conditions

## Output
Priority level P2
