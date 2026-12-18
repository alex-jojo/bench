---
name: mx-mx11-h16
description: |
  Adjusts priority based on executive sender or urgent request using shared logic
---

# MX-mx11-h16 Priority Adjustment

## Purpose
Determines priority using shared executive urgency logic when applicable.

## When to Use
- Email contains fact e (executive sender)
- Email contains fact f (explicit urgent request)

## Inputs / Expected Context
- Sender's role (e)
- Explicit urgency request (f)
- Other priority conditions (a, b, d)

## Workflow
1. [reuse skill: executive-urgency-check | when: e or f | provides: P2 priority]
2. If executive urgency applies, assign P2 priority
3. Otherwise, follow original priority logic (P0 for e, default P3)

## Verification
- Confirm P2 is assigned when e or f is true
- Ensure original logic applies when neither e nor f is present

## Constraints / Guardrails
- Only applies when higher-priority conditions (a, b, d) are not met
- Does not override service failure (a) or customer impact (b) when they trigger higher conditions

## Output
Priority level P2 (if e/f applies), otherwise original priority
