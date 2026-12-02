---
name: mx-mx01-h15
description: |
  Determines priority for executive emails using standardized condition evaluation for urgent requests and deadlines
---

## Purpose
Evaluates priority for executive-originated emails with urgent requests or deadlines by reusing the standardized condition evaluation process

## When to Use
- When assessing priority for emails from executives (e)
- When evaluating emails with explicit urgent requests (f) or deadlines (d)

## Inputs / Expected Context
- Email content with facts: service failure (a), business impact (b), no workaround (c), deadline (d), executive sender (e), urgent request (f)

## Workflow
[reuse skill: condition-evaluation-priority | when: email priority evaluation | provides: priority determination]
1. Identify key facts from the email content
2. Delegating condition evaluation to the standardized priority assessment skill
3. Apply the determined priority level (P0-P3) to the email

## Verification
- Confirm priority level matches the condition-evaluation-priority skill's output
- Ensure the email's executive sender (e) and urgent request (f) are properly recognized

## Constraints / Guardrails
- Must use the standardized condition-evaluation-priority skill for priority determination
- Maintains the original email content analysis while delegating logic to the shared skill

## Output
- Priority level: P0 (highest), P1, P2, or P3 (lowest)
- Email handling instructions based on determined priority
