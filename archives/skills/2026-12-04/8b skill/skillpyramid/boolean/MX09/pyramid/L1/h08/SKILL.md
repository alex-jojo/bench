---
name: mx-mx09-h08
description: |
  Evaluates email priority using the standardized priority-assignment-conditions skill
---

# Email Priority Evaluation

## Purpose
Determines email priority by reusing the standardized priority-assignment-conditions skill to evaluate six conditions (a-f) in organizational policy order.

## When to Use
- When assessing email priority under organizational policy
- When any of the six conditions (a-f) are present in the email
- When other priority rules (e.g., executive override) are not applicable

## Inputs / Expected Context
- Email content with facts a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive), f (urgent request)
- Organizational priority policy (P0 > P1 > P2 > P3)

## Workflow
1. [reuse skill: priority-assignment-conditions | when: email priority evaluation | provides: P0-P3 assignment]
2. Use the output priority from the referenced skill as the final determination

## Verification
- Confirm the referenced skill's conditions match the email's facts
- Validate the output priority aligns with the organizational policy order
- Cross-check with historical feedback records

## Constraints / Guardrails
- **Absolute Priority**: a/b/c always override d/e/f
- **Non-Negotiable**: Even executives (e) or deadlines (d) cannot elevate priority beyond P0 if a/b/c apply
- **Ordered Evaluation**: Conditions are strictly evaluated in sequence (1 > 2 > 3) via the referenced skill

## Output
- **P0** when a, b, or c is true
- **P1** when d/e apply but a/b/c are false
- **P2** when f is true but Conditions 1-2 are false
- **P3** as default when no conditions are met
