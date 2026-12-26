---
name: MX-mx03-h14
description: |
  Priority Assignment with Executive Urgency Check
---

# Priority Assignment with Executive Urgency Check

## Purpose
Assign priority based on service failure, business impact, deadlines, and executive urgency using a reusable rule for P0 priority.

## When to Use
When evaluating email priority based on conditions a, b, c, d, e, f.

## Inputs / Expected Context
- Observations of a (service failure), b (business impact), c (workaround), d (deadline), e (executive sender), f (urgent request)

## Workflow
1. [reuse skill: executive-urgent-action-p0 | when: e AND f | provides: P0 priority]
2. If (b OR c) is true, assign P1.
3. If (d AND e) is true, assign P2.
4. If none apply, use the default priority of P3.

## Verification
- Confirm P0 is assigned when e and f are true via the reused rule.
- Validate P1/P2/P3 assignments match condition logic.

## Constraints / Guardrails
- The executive urgency rule (e AND f) must be evaluated first.
- Conditions are evaluated in order; earlier matches override later ones.

## Output
Assigned priority (P0-P3) based on email content and conditions.
