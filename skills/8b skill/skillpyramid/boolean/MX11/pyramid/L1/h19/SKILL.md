---
name: mx-mx11-h19
description: |
  Evaluates email priority with executive urgency check
---

# Email Priority Evaluation

## Purpose
Determines email priority by checking for executive sender or urgent request, then evaluating other conditions.

## When to Use
- Email contains fact e (executive sender)
- Email contains fact f (explicit urgent request)
- Other priority conditions (a, b, d) are not met

## Inputs / Expected Context
- Sender's role (e)
- Explicit urgency request (f)
- Service failure (a)
- Customer business impact (b)
- Stated deadline (d)

## Workflow
1. [reuse skill: executive-urgency-check | when: e or f | provides: P2 priority]
2. If any higher priority conditions (a, b, d) are true, assign corresponding priority
3. If no conditions apply, default to P3

## Verification
- Confirm P2 is assigned when e or f is true
- Ensure higher priority conditions (a, b, d) override this check
- Verify default P3 is used when no conditions apply

## Constraints / Guardrails
- Only applies when higher priority conditions are not met
- Does not override service failure (a) or customer impact (b)
- Must check for a, b, d before applying this rule

## Output
Priority level P2 (if e/f), P0/P1 (if a/b/d), or P3 (default)
