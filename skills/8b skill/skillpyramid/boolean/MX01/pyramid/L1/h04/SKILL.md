---
name: mx-mx01-h04
description: |
  Determines email priority by delegating to condition-evaluation-priority skill
---

## Purpose
Evaluates email priority using the standardized condition evaluation process from condition-evaluation-priority.

## When to Use
- When assessing email priority according to organizational policies
- When evaluating service failure, business impact, or urgent requests

## Inputs / Expected Context
- Email content with facts: service failure (a), business impact (b), no workaround (c), deadline (d), executive sender (e), urgent request (f)

## Workflow
[reuse skill: condition-evaluation-priority | when: email priority evaluation | provides: ordered condition checking]

## Verification
- Confirm priority level matches the first true condition in the evaluation order
- Ensure no condition is evaluated after a higher-priority condition is met

## Constraints / Guardrails
- Delegates to condition-evaluation-priority for strict condition ordering
- No condition can override a higher-priority condition
- Default (P3) only applies if all conditions are false

## Output
- Priority level: P0 (highest), P1, P2, or P3 (lowest)
