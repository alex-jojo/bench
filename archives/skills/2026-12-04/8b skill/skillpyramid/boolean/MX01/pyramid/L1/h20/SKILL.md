---
name: mx-mx01-h20
description: |
  Determines email priority by delegating condition evaluation to the condition-evaluation-priority skill
---

## Purpose
Determines email priority by delegating condition evaluation to the condition-evaluation-priority skill

## When to Use
- When assessing email priority according to organizational policies
- When evaluating service failure, business impact, or urgent requests

## Inputs / Expected Context
- Email content with facts: service failure (a), business impact (b), no workaround (c), deadline (d), executive sender (e), urgent request (f)

## Workflow
1. [reuse skill: condition-evaluation-priority | when: email priority evaluation | provides: ordered condition assessment]
2. Use the returned priority level to classify the email

## Verification
- Confirm priority level matches the output of the condition-evaluation-priority skill
- Ensure the priority determination follows the specified condition order

## Constraints / Guardrails
- Must use the condition-evaluation-priority skill for priority determination
- Cannot modify the condition evaluation order
- Default (P3) only applies if all conditions are false

## Output
- Priority level: P0 (highest), P1, P2, or P3 (lowest)
