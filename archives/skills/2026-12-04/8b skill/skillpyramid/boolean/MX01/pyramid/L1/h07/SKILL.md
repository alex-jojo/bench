---
name: mx-mx01-h07
description: |
  Determines email priority by reusing the condition-evaluation-priority skill for standardized condition evaluation
---

## Purpose
Determines email priority by reusing the condition-evaluation-priority skill's standardized condition evaluation process for urgency assessment.

## When to Use
- When assessing email priority according to organizational policies
- When evaluating service failure, business impact, or urgent requests

## Inputs / Expected Context
- Email content with facts: service failure (a), business impact (b), no workaround (c), deadline (d), executive sender (e), urgent request (f)

## Workflow
[reuse skill: condition-evaluation-priority | when: email priority determination | provides: priority level P0-P3]

## Verification
- Confirm priority level matches the condition-evaluation-priority skill's output
- Ensure no condition is evaluated after a higher-priority condition is met

## Constraints / Guardrails
- Delegates condition evaluation to condition-evaluation-priority skill
- Maintains strict condition evaluation order from the referenced skill
- Default (P3) only applies if all conditions are false

## Output
- Priority level: P0 (highest), P1, P2, or P3 (lowest)
