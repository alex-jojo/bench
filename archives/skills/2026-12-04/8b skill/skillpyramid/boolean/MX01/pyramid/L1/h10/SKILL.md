---
name: mx-mx01-h10
description: |
  Determines email priority by leveraging a shared condition evaluation framework to ensure consistent priority determination across all email assessments.
---

## Purpose
Identifies email priority by leveraging a shared condition evaluation framework to ensure consistent priority determination across all email assessments.

## When to Use
- When evaluating email urgency based on service failures, business impact, deadlines, or executive involvement
- When resolving priority conflicts between multiple conditions

## Inputs / Expected Context
- Email content containing facts: service failure (a), business impact (b), no workaround (c), deadline (d), executive sender (e), urgent request (f)

## Workflow
1. [reuse skill: condition-evaluation-priority | when: email priority assessment | provides: standardized condition hierarchy]
2. Return the calculated priority level (P0-P3) from the referenced skill's evaluation

## Verification
- Confirm priority level matches the first true condition in the referenced skill's evaluation order
- Validate that no conditions are re-evaluated after a higher-priority condition is met

## Constraints / Guardrails
- Must use the referenced skill's exact condition evaluation order
- Cannot introduce new priority rules outside the referenced skill's logic
- Maintains the original skill's ambiguity handling for untested condition interactions

## Output
- Priority level: P0 (highest), P1, P2, or P3 (lowest)
