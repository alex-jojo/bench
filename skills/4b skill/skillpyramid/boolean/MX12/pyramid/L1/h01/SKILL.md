---
name: MX-mx12-h01
description: |
  Determines email priority using a shared logic skill for conditional evaluation
---

# MX-mx12-h01

## Purpose
Assigns email priority (P0-P3) by delegating conditional evaluation to a shared priority determination skill

## When to Use
- Email urgency assessment
- Service failure reporting
- Customer impact analysis
- Deadline and executive sender scenarios

## Inputs / Expected Context
- a: Service failure flag (true/false)
- b: Customer business impact (true/false)
- c: No workaround available (true/false)
- d: Deadline specified (true/false)
- e: Sender is executive (true/false)
- f: Urgent action requested (true/false)

## Workflow
[reuse skill: determine-email-priority | when: a, b, c, d, e, f are provided | provides: priority level]
The skill delegates priority calculation to the shared determination logic, ensuring consistent evaluation of conditions in order of urgency.

## Verification
- Confirm the shared skill correctly evaluates conditions in strict order
- Validate priority matches the first true condition
- Ensure default applies when no conditions are met

## Constraints / Guardrails
- Conditions must be checked in the specified order
- Deadline (d) and executive (e) must both be true for condition 3
- Urgent request (f) alone does not override other conditions
- Default applies only when all conditions are false

## Output
Priority level (P0, P1, P2, or P3) based on first true condition
