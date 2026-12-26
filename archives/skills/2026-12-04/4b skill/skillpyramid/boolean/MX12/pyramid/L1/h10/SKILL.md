---
name: MX-mx12-h10
description: |
  Evaluates email priority using a shared determination logic for service failure, customer impact, and executive urgency.
---

# MX-mx12-h10

## Purpose
Assess email urgency based on service failure, customer impact with no workaround, or executive urgency with deadlines.

## When to Use
- Emails from executives requesting urgent action
- Reports of customer work blockage with no workaround
- Service failure notifications with urgent requests

## Inputs / Expected Context
- a: Service failure flag (true/false)
- b: Customer business impact (true/false)
- c: No workaround available (true/false)
- d: Deadline specified (true/false)
- e: Sender is executive (true/false)
- f: Urgent action requested (true/false)

## Workflow
1. [reuse skill: determine-email-priority | when: a, b, c, d, e, f | provides: priority level]
2. Output the determined priority level (P0-P3)

## Verification
- Confirm the reuse reference correctly delegates to the shared priority determination logic
- Validate that conditions are evaluated in the specified order
- Ensure the priority matches the first true condition in the shared logic

## Constraints / Guardrails
- Reuse reference must use the exact conditions from the shared skill
- No local priority calculation logic is implemented
- Default behavior remains P3 when no conditions are met

## Output
Priority level (P0, P1, P2, or P3) based on the shared determination logic
