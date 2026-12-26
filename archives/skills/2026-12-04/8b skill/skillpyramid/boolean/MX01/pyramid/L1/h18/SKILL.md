---
name: mx-mx01-h18
description: |
  Prioritizes emails with service failure (a) by delegating to the shared condition-evaluation-priority skill
---

## Purpose
Determines email priority by delegating to the shared condition-evaluation process specifically for service failure (a) cases, ensuring strict adherence to the priority evaluation order.

## When to Use
- When assessing emails with confirmed service failure (a) and no higher-priority conditions (f, d, or e)
- When business impact (b) or no workaround (c) is present but not overriding

## Inputs / Expected Context
- Email content with facts: service failure (a), business impact (b), no workaround (c), deadline (d), executive sender (e), urgent request (f)

## Workflow
1. [reuse skill: condition-evaluation-priority | when: service failure detected | provides: priority determination]

## Verification
- Confirm priority matches condition-evaluation-priority output
- Ensure service failure (a) triggers the shared evaluation process without overriding higher-priority conditions

## Constraints / Guardrails
- Must use condition-evaluation-priority for all priority determinations
- Cannot override condition-evaluation-priority results
- Only applies when service failure (a) is present and higher-priority conditions (f, d, e) are absent

## Output
- Priority level: P0 (highest), P1, P2, or P3 (lowest)
