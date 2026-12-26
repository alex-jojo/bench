---
name: mx-mx09-h05
description: |
  Determines email priority by delegating to the priority-assignment-conditions skill for structured evaluation of six conditions
---

# Email Priority Assignment

## Purpose
Assigns email priority (P0-P3) by evaluating six conditions using the priority-assignment-conditions skill, ensuring consistent organizational policy adherence.

## When to Use
- When assessing email priority based on service failure, customer impact, deadlines, or executive involvement
- When delegating priority evaluation to a standardized shared capability
- When other priority rules (e.g., executive override) are not applicable

## Inputs / Expected Context
- Email content with facts a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive), f (urgent request)
- Organizational priority policy (P0 > P1 > P2 > P3)

## Workflow
[reuse skill: priority-assignment-conditions | when: email priority evaluation | provides: structured condition checking]

## Verification
- Confirm the skill correctly delegates to priority-assignment-conditions
- Validate that all six conditions are evaluated in the defined order
- Ensure P0 is assigned when a, b, or c is true
- Confirm P1/P2/P3 follow the condition hierarchy

## Constraints / Guardrails
- **Mandatory Delegation**: Must use priority-assignment-conditions for condition evaluation
- **Non-Negotiable Order**: Conditions are strictly evaluated in sequence (1 > 2 > 3)
- **No Overrides**: Cannot implement custom priority logic outside the shared skill

## Output
- **P0** when a, b, or c is true
- **P1** when d/e apply but a/b/c are false
- **P2** when f is true but Conditions 1-2 are false
- **P3** as default when no conditions are met
