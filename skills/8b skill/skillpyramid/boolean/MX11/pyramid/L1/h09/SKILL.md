---
name: mx-mx11-h09
description: |
  Determines priority based on executive sender or urgent request, delegating to specialized skill for e/f conditions
---

# Priority Determination (Executive Urgency)

## Purpose
Assigns priority based on executive sender (e) or urgent request (f) when higher-priority conditions (a, b, d) are not met.

## When to Use
- Email contains fact e (executive sender)
- Email contains fact f (explicit urgent request)
- Higher-priority conditions (a, b, d) are not met

## Inputs / Expected Context
- Sender's role (e)
- Explicit urgency request (f)
- Service failure (a)
- Customer impact (b)
- Deadline (d)

## Workflow
1. [reuse skill: executive-urgency-check | when: e or f | provides: P2 trigger]
2. If any higher-priority conditions (a, b, d) are met, defer to those conditions
3. If no higher-priority conditions are met, assign P2 priority

## Verification
- Confirm P2 is assigned when e or f is true and higher conditions are not met
- Ensure higher-priority conditions (a, b, d) override e/f triggers when applicable

## Constraints / Guardrails
- Only applicable when higher-priority conditions (a, b, d) are not met
- Does not override service failure (a) or customer impact (b) when they trigger higher conditions

## Output
Priority level P2 (when e/f is true and higher conditions are not met)
