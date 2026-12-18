---
name: mx-mx02-h08
description: |
  Skill Induction with priority evaluation via reusable condition-checking
---

## Skill Induction

**Observations Establish:**
- [reuse skill: condition-priority-evaluation | when: email priority evaluation | provides: condition-based priority]

## Purpose
Evaluates email priority using standardized condition-checking logic from a reusable skill.

## When to Use
- When determining the urgency of an email based on service failure, business impact, workaround availability, deadlines, executive involvement, or urgent requests.

## Inputs / Expected Context
- Facts a (service failure), b (business impact), c (no workaround), d (deadline), e (executive sender), f (urgent request)

## Workflow
1. [reuse skill: condition-priority-evaluation | when: email priority evaluation | provides: condition-based priority]
2. Apply returned priority level to email classification

## Verification
- Confirm the reused condition-priority-evaluation skill returns expected priority based on input facts.
- Ensure no conditions are evaluated after the first true one.

## Constraints / Guardrails
- Conditions must be evaluated in the specified order via the reused skill.
- All six facts (a, b, c, d, e, f) must be used exactly once across conditions.

## Output
- Priority level P0, P1, P2, or P3 based on the first true condition.
