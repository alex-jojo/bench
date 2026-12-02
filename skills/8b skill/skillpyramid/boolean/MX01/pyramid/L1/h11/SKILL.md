---
name: mx-mx01-h11
description: |
  Determines email priority by delegating condition evaluation to a shared skill
---

## Purpose
Evaluates email priority based on organizational policies by reusing a shared condition-evaluation process

## When to Use
- When assessing email priority according to organizational policies
- When evaluating service failure, business impact, or urgent requests

## Inputs / Expected Context
- Email content with facts: service failure (a), business impact (b), no workaround (c), deadline (d), executive sender (e), urgent request (f)

## Workflow
1. [reuse skill: condition-evaluation-priority | when: email priority evaluation | provides: ordered condition checking]
2. Assign priority level based on the evaluation result: P0 (highest), P1, P2, or P3 (lowest)

## Verification
- Confirm priority level matches the first true condition in the evaluation order
- Ensure no condition is evaluated after a higher-priority condition is met

## Constraints / Guardrails
- Conditions must be evaluated in strict order as defined by the shared skill
- No condition can override a higher-priority condition
- Default (P3) only applies if all conditions are false

## Output
- Priority level: P0 (highest), P1, P2, or P3 (lowest)
