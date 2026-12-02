---
name: mx-mx09-h01
description: |
  Determines email priority by delegating to the priority-assignment-conditions skill
---

# MX-mx09-h01 Priority Assignment

## Purpose
Assigns email priority using the shared priority evaluation logic from priority-assignment-conditions.

## When to Use
- When evaluating emails from executives (e) or other priority conditions
- When delegating priority assignment to standardized logic

## Inputs / Expected Context
- Email content with facts a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive), f (urgent request)
- Organizational priority policy (P0 > P1 > P2 > P3)

## Workflow
[reuse skill: priority-assignment-conditions | when: email priority evaluation | provides: structured condition checks]

## Verification
- Confirm condition evaluation matches priority-assignment-conditions logic
- Validate that executive status (e) is properly considered in condition 2
- Cross-check with historical feedback records

## Constraints / Guardrails
- **Delegation**: All priority logic must be handled by priority-assignment-conditions
- **Non-Negotiable**: No local overrides to the shared evaluation logic
- **Ordered Evaluation**: Conditions are strictly evaluated in sequence (1 > 2 > 3)

## Output
- **P0** when a, b, or c is true
- **P1** when d/e apply but a/b/c are false
- **P2** when f is true but Conditions 1-2 are false
- **P3** as default when no conditions are met
