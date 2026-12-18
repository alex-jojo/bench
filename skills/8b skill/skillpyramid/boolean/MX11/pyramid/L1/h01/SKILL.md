---
name: mx-mx11-h01
description: |
  Determines priority based on executive urgency using shared component and higher-priority conditions
---

# Priority Determination (Executive Urgency with Guardrails)

## Purpose
Assigns priority based on executive urgency (e/f) while respecting higher-priority conditions (a, b, d) and defaulting to P3.

## When to Use
- Email contains executive sender (e)
- Email contains explicit urgent request (f)
- Higher-priority conditions (a, b, d) must be evaluated first

## Inputs / Expected Context
- Sender's role (e)
- Explicit urgency request (f)
- Service failure (a)
- Customer impact (b)
- Deadline (d)

## Workflow
1. Check for service failure (a) → assign P0 if true
2. Check for customer impact (b) → assign P1 if true
3. Check for deadline (d) → assign P2 if true
4. [reuse skill: executive-urgency-check | when: e or f | provides: P2]
5. Default to P3 if no conditions apply

## Verification
- Confirm P0 for service failure (a)
- Confirm P1 for customer impact (b)
- Confirm P2 for deadline (d) or executive urgency (e/f)
- Ensure P3 default behavior when no conditions apply

## Constraints / Guardrails
- Higher-priority conditions (a, b, d) must be evaluated before e/f
- Does not override service failure (a) or customer impact (b) when they trigger higher conditions
- Must evaluate conditions in specified order

## Output
Priority level (P0/P1/P2 based on conditions, default P3)
