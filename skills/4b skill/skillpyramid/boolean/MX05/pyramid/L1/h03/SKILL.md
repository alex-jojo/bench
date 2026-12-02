---
name: MX-mx05-h03
description: |
  Determines email priority using a hierarchical assessment of service failure, business impact, and other conditions, delegating to a shared priority evaluation skill.
---

# MX-mx05-h03: Email Priority Determination

## Purpose
Delegates email priority assessment to a shared hierarchical evaluation skill, ensuring consistency across service failure, business impact, and urgency conditions.

## When to Use
- When evaluating email urgency based on service failure, business impact, or explicit requests.
- When prioritizing tasks with defined escalation rules.

## Inputs / Expected Context
- Email content with factual claims (e.g., "service failure," "deadline," "urgent request").
- Boolean flags for each of the six conditions (a-f).
- Default priority level (P3).

## Workflow
[reuse skill: hierarchical-priority-assessment | when: conditions a-f are evaluated | provides: priority determination based on hierarchical conditions]

## Verification
- Confirm the priority by cross-checking the email content against the conditions.
- Validate that the first true condition in the hierarchy is applied.

## Constraints / Guardrails
- Conditions must be evaluated in the specified order (a → b → c → d → e → f).
- The default (P3) applies only if no conditions are met.
- Executive involvement (e) and urgent requests (f) may override lower-priority conditions in specific contexts.

## Output
A priority level (P0, P1, P2, or P3) determined by the first true condition in the hierarchy.
