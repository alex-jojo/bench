---
name: mx-mx01-h08
description: |
  Identifies priority for emails with service failure and executive sender using shared condition evaluation
---

## Purpose
Identifies priority for emails with service failure (a) and executive sender (e) scenarios using the shared condition evaluation process

## When to Use
- When assessing emails with service failure (a) and executive sender (e)
- When evaluating business impact (b) with available workaround (c is false)

## Inputs / Expected Context
- Email content with facts: service failure (a), business impact (b), no workaround (c), executive sender (e)

## Workflow
1. Confirm service failure (a) and business impact (b) are present
2. Verify workaround exists (c is false)
3. Confirm sender is executive (e)
4. [reuse skill: condition-evaluation-priority | when: (a AND b AND e) | provides: priority determination]

## Verification
- Confirm priority is determined through the shared evaluation process
- Ensure conditions are evaluated in the correct order

## Constraints / Guardrails
- Must use the shared evaluation process for priority determination
- Cannot override condition evaluation order
- Only applicable when all required facts (a, b, e) are present

## Output
- Priority level: P0 (highest), P1, P2, or P3 (lowest)
