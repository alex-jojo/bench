---
name: MX-mx12-h19
description: |
  Evaluates email priority using a standardized logic for service failures, customer impact, and urgent requests.
---

# MX-mx12-h19: Email Priority Assessment

## Purpose
Assess email urgency by applying a standardized priority logic based on service failure, customer impact, and urgent requests.

## When to Use
- Emails reporting service failures with customer impact or deadlines
- Urgent requests from executives or with tight deadlines

## Inputs / Expected Context
- a: Service failure flag (true/false)
- b: Customer business impact (true/false)
- c: No workaround available (true/false)
- d: Deadline specified (true/false)
- e: Sender is executive (true/false)
- f: Urgent action requested (true/false)

## Workflow
1. [reuse skill: determine-email-priority | when: a, b, c, d, e, f | provides: priority level]
2. Use the standardized logic to determine the priority based on the first true condition.

## Verification
- Confirm the reuse reference correctly delegates to the priority determination skill
- Validate that the priority logic follows the specified order of conditions
- Ensure the output aligns with the standardized priority levels (P0-P3)

## Constraints / Guardrails
- Reuse reference must correctly map input conditions to the priority skill
- No modifications to the priority skill's logic
- Default behavior remains as defined in the priority skill

## Output
Priority level (P0, P1, P2, or P3) based on the standardized evaluation criteria
