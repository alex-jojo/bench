---
name: mx-mx01-h01
description: |
  Determines email priority for executive communications using the shared condition evaluation process
---

## Purpose
Determines email priority for executive communications using the shared condition evaluation process

## When to Use
- When assessing priority for emails from executives
- When evaluating emails with executive sender (e) and no other priority conditions

## Inputs / Expected Context
- Email content with facts: service failure (a), business impact (b), no workaround (c), deadline (d), executive sender (e), urgent request (f)

## Workflow
1. [reuse skill: condition-evaluation-priority | when: email priority determination | provides: ordered condition assessment]
2. Confirm priority level matches the first true condition in the evaluation order
3. Verify no higher-priority conditions were overlooked

## Verification
- Confirm priority level matches the shared condition evaluation outcome
- Ensure no conditions were evaluated after a higher-priority condition was met

## Constraints / Guardrails
- Must use the shared condition evaluation process
- Cannot override the evaluation order
- Default (P3) only applies if all conditions are false

## Output
- Priority level: P0 (highest), P1, P2, or P3 (lowest)
