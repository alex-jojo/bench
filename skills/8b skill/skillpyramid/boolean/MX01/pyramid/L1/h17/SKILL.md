---
name: mx-mx01-h17
description: |
  Identifies email priority by delegating to the standardized condition-evaluation process
---

## Purpose
Identifies email priority using the standardized condition-evaluation process from condition-evaluation-priority

## When to Use
- When assessing email urgency based on organizational priority rules
- When evaluating service failures, business impact, or urgent requests

## Inputs / Expected Context
- Email content with facts: service failure (a), business impact (b), no workaround (c), deadline (d), executive sender (e), urgent request (f)

## Workflow
[reuse skill: condition-evaluation-priority | when: email priority assessment | provides: ordered condition checking]

## Verification
- Confirm priority level matches the condition-evaluation-priority output
- Ensure conditions are evaluated in the correct order as defined in the referenced skill

## Constraints / Guardrails
- Must use the exact condition-evaluation-priority skill for consistency
- Cannot modify the evaluation order or condition logic
- Default behavior (P3) follows the referenced skill's specifications

## Output
- Priority level: P0 (highest), P1, P2, or P3 (lowest)
