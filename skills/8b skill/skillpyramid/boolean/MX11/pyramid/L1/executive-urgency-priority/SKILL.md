---
name: executive-urgency-priority
description: |
  Assigns P2 priority using executive-urgency-check for e/f conditions
---

# Executive Urgency Priority

## Purpose
Determines P2 priority using executive-urgency-check when the sender is an executive (e) or explicitly requests urgent action (f).

## When to Use
- Email contains fact e (executive sender)
- Email contains fact f (explicit urgent request)

## Inputs / Expected Context
- Sender's role (e)
- Explicit urgency request (f)

## Workflow
1. [reuse skill: executive-urgency-check | when: e or f | provides: P2]
2. Assign P2 priority based on check result

## Verification
- Confirm priority is P2 when e or f is true
- Ensure no higher-priority conditions (a, b, d) override

## Constraints / Guardrails
- Only applicable when higher-priority conditions (a, b, d) are not met
- Does not override service failure (a) or customer impact (b) when they trigger higher conditions

## Output
Priority level P2
