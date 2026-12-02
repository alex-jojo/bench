---
name: condition-evaluation-priority
description: |
  Evaluates email priority based on ordered conditions (f, d/e, a/b/c) to determine P0-P3
---

## Purpose
Determines email priority by evaluating conditions in order of urgency: urgent request (f), deadline/executive (d/e), service impact (a/b/c).

## When to Use
- When assessing email priority according to organizational policies
- When evaluating service failure, business impact, or urgent requests

## Inputs / Expected Context
- Email content with facts: service failure (a), business impact (b), no workaround (c), deadline (d), executive sender (e), urgent request (f)

## Workflow
1. Check if urgent request (f) is explicitly stated → P0
2. If not, check for deadline (d) or executive sender (e) → P1
3. If neither, check for service failure (a), business impact (b), or no workaround (c) → P2
4. Default to P3 if none of the above conditions are met

## Verification
- Confirm priority level matches the first true condition in the evaluation order
- Ensure no condition is evaluated after a higher-priority condition is met

## Constraints / Guardrails
- Conditions must be evaluated in strict order
- No condition can override a higher-priority condition
- Default (P3) only applies if all conditions are false

## Output
- Priority level: P0 (highest), P1, P2, or P3 (lowest)

[reuse skill: condition-evaluation-priority | when: email priority evaluation | provides: standardized condition checking]
