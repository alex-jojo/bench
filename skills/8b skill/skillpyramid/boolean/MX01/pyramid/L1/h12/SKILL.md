---
name: mx-mx01-h12
description: |
  Determines email priority by reusing condition-evaluation-priority for ordered condition checks
---

## Purpose
Identifies email priority using the standardized condition evaluation process from condition-evaluation-priority

## When to Use
- When assessing email urgency based on service failures, business impact, and deadlines
- When evaluating executive correspondence or urgent requests

## Inputs / Expected Context
- Email content with facts: service failure (a), business impact (b), no workaround (c), deadline (d), executive sender (e), urgent request (f)

## Workflow
[reuse skill: condition-evaluation-priority | when: email priority assessment | provides: ordered condition checking]
1. Evaluate conditions in order: urgent request (f) → deadline/executive (d/e) → service impact (a/b/c)
2. Return priority level based on first true condition
3. Default to P3 if no conditions are met

## Verification
- Confirm priority level matches condition-evaluation-priority's output
- Ensure conditions are evaluated in the specified order

## Constraints / Guardrails
- Must use the exact condition-evaluation-priority skill
- Cannot modify the evaluation order or condition logic
- Maintains original priority labeling (P0) for valid cases

## Output
- Priority level: P0 (highest), P1, P2, or P3 (lowest)
