---
name: mx-mx02-h05
description: |
  Determines email priority by reusing standardized condition-checking logic from condition-priority-evaluation
---

## Purpose
Evaluates email priority using shared condition-checking logic to determine urgency based on service failures, business impact, deadlines, and executive involvement.

## When to Use
- When determining email priority based on service failure reports, business impact, workaround availability, deadlines, executive senders, or urgent requests.

## Inputs / Expected Context
- Facts a (service failure), b (business impact), c (no workaround), d (deadline), e (executive sender), f (urgent request)

## Workflow
[reuse skill: condition-priority-evaluation | when: email priority evaluation | provides: standardized condition-checking process]
1. Confirm priority is determined through the shared condition-checking process
2. Apply the first true condition's priority (P0-P2) from the shared logic
3. Default to P3 if all conditions are false

## Verification
- Confirm the first true condition from condition-priority-evaluation is applied
- Ensure no conditions are evaluated after the first true one

## Constraints / Guardrails
- Must use the exact condition order from condition-priority-evaluation
- All six facts (a, b, c, d, e, f) must be used exactly once across conditions
- Cannot modify the shared condition-checking logic in this skill

## Output
- Priority level P0, P1, P2, or P3 based on the first true condition from condition-priority-evaluation
