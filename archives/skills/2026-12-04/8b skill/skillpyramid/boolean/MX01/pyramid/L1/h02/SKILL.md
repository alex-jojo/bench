---
name: mx-mx01-h02
description: |
  Determines email priority by delegating to the standardized condition-evaluation-priority skill
---

## Purpose
Evaluates email priority using the standardized condition evaluation process from condition-evaluation-priority

## When to Use
- When determining priority for emails with service failures, deadlines, or executive requests
- When delegating priority assessment to a shared evaluation framework

## Inputs / Expected Context
- Email content with facts: service failure (a), business impact (b), no workaround (c), deadline (d), executive sender (e), urgent request (f)

## Workflow
1. [reuse skill: condition-evaluation-priority | when: priority assessment | provides: ordered condition evaluation]
2. Follow the output priority level from the shared skill's evaluation

## Verification
- Confirm priority level matches the shared skill's output
- Ensure no local condition overrides the shared evaluation order

## Constraints / Guardrails
- Strictly follow the shared skill's condition evaluation order
- No local modifications to priority logic allowed
- Default (P3) only applies if all conditions are false per shared skill

## Output
- Priority level: P0 (highest), P1, P2, or P3 (lowest)
