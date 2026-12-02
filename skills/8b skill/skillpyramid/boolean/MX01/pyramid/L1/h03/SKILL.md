---
name: mx-mx01-h03
description: |
  Determines email priority by reusing the condition-evaluation-priority skill for ordered condition checks
---

## Purpose
Identifies email priority using the standardized condition evaluation process for urgent requests and other priority factors.

## When to Use
- When assessing email urgency based on organizational priority rules
- When evaluating service failures, business impact, or urgent requests

## Inputs / Expected Context
- Email content with facts: service failure (a), business impact (b), no workaround (c), deadline (d), executive sender (e), urgent request (f)

## Workflow
[reuse skill: condition-evaluation-priority | when: email priority evaluation | provides: ordered condition checking for P0-P3]

## Verification
- Confirm priority level matches the first true condition from the referenced skill's evaluation
- Ensure no condition is evaluated after a higher-priority condition is met

## Constraints / Guardrails
- Relies on strict condition order from the referenced skill
- Default (P3) only applies if all conditions are false
- Maintains original priority rule: urgent requests (f) override all other conditions

## Output
- Priority level: P0 (highest), P1, P2, or P3 (lowest)
