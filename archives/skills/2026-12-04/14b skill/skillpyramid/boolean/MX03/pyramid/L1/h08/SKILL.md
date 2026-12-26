---
name: MX-mx03-h08
description: |
  Provisional Skill for Future Cases with Executive Urgency Check
---

# Provisional Skill for Future Cases

## Purpose
Determine priority when emails contain service failures, business impact, and deadlines, delegating executive urgency checks to a shared rule.

## When to Use
When an email contains a service failure (a), business impact (b), no workaround (c), and a deadline (d), but may also include an explicit urgent request (f) from an executive (e).

## Inputs / Expected Context
- a (service failure)
- b (business impact)
- c (no workaround)
- d (deadline specified)
- f (explicit urgent request)
- e (executive sender)

## Workflow
1. [reuse skill: executive-urgent-action-p0 | when: e and f | provides: P0 priority]
2. If the reuse reference confirms P0 priority, assign it immediately.
3. If not, evaluate the combination of a, b, c, and d. 
4. If a deadline (d) is specified, assign P1 priority (as observed in H08 case).
5. If no deadline is present, assign P0 priority based on a, b, and c.

## Verification
- Confirm P0 via reuse reference when e and f are true.
- Validate deadline presence (d) triggers P1 in absence of e/f.
- Ensure original H08 case logic remains intact for non-executive scenarios.

## Constraints / Guardrails
- Executive urgency (e/f) is evaluated via the shared rule executive-urgent-action-p0.
- Original H08 case logic applies only when e/f are false.
- Does not handle cases where e is true but f is false.

## Output
P0 or P1 priority assigned based on presence of e/f (via shared rule) or deadline (d).
