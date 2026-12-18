---
name: condition-priority-evaluation
description: |
  Evaluates email priority using standardized condition checks and priority mapping
---

## Purpose
Determines email priority by evaluating conditions in a fixed order and applying the first true condition's priority.

## When to Use
- When assessing email urgency based on service failure, business impact, workaround availability, deadlines, executive involvement, or urgent requests.

## Inputs / Expected Context
- Facts a (service failure), b (business impact), c (no workaround), d (deadline), e (executive sender), f (urgent request)

## Workflow
1. Check condition 1: (a AND b) OR (d AND e) → P0
2. Check condition 2: (c OR f) → P1
3. Check condition 3: (e OR f) → P2
4. Default to P3 if all conditions are false

[reuse skill: condition-priority-evaluation | when: evaluating conditions | provides: priority determination]

## Verification
- Confirm the first true condition and apply its corresponding priority.
- Ensure no conditions are evaluated after the first true one.

## Constraints / Guardrails
- Conditions must be evaluated in the specified order.
- All six facts (a, b, c, d, e, f) must be used exactly once across conditions.

## Output
- Priority level P0, P1, P2, or P3 based on the first true condition.
