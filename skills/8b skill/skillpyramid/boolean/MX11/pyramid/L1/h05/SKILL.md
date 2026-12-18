---
name: mx-mx11-h05
description: |
  Determines priority based on executive sender or urgent request using reusable executive urgency logic
---

# MX-MX11-H05 Priority Determination

## Purpose
Assigns P2 priority when the sender is an executive or explicitly requests urgent action, using a reusable component for consistent handling.

## When to Use
- Email contains fact e (executive sender)
- Email contains fact f (explicit urgent request)

## Inputs / Expected Context
- Sender's role (e)
- Explicit urgency request (f)
- Other priority conditions (a, b, c, d)

## Workflow
1. [reuse skill: executive-urgency-check | when: e or f | provides: P2 priority]
2. If priority is P2, finalize as P2
3. If not, evaluate remaining conditions (a, b, c, d) in order
4. Default to P3 if no conditions apply

## Verification
- Confirm P2 is assigned when e or f is true via the reused skill
- Validate fallback to other conditions when executive/urgent factors are absent

## Constraints / Guardrails
- Reused skill handles e/f conditions exclusively
- Does not override higher-priority conditions (a, b, d) when they apply
- Maintains original condition evaluation order for consistency

## Output
Priority level P2 (if e/f apply) or result from remaining conditions
