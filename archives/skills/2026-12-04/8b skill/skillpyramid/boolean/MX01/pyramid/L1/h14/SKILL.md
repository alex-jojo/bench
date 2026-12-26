---
name: mx-mx01-h14
description: |
  Determines email priority by leveraging the shared condition-evaluation-priority skill for urgency assessment
---

## Purpose
Determines email priority by leveraging the shared condition-evaluation-priority skill to assess urgency based on service failure, deadline, and business impact

## When to Use
- When evaluating email priority for service failures with deadlines and business impact
- When the email lacks explicit urgency or executive involvement

## Inputs / Expected Context
- Email content with facts: service failure (a), business impact (b), deadline (d)
- Context indicating no explicit urgency (f) or executive sender (e)

## Workflow
[reuse skill: condition-evaluation-priority | when: email priority assessment | provides: priority level]
1. Evaluate conditions using the shared condition-evaluation-priority skill
2. Priority is determined by the first true condition in the evaluation order

## Verification
- Confirm priority level matches the shared skill's evaluation output
- Ensure conditions are evaluated in the correct order (f > d/e > a/b/c)

## Constraints / Guardrails
- Must use the shared condition-evaluation-priority skill for priority determination
- Cannot override the shared skill's condition evaluation order
- Default (P3) only applies if all conditions are false

## Output
- Priority level: P0 (highest), P1, P2, or P3 (lowest)
