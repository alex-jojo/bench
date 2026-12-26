---
name: mx-mx09-h14
description: |
  Evaluates email priority based on service failure, customer impact, and other conditions using a standardized condition-checking skill
---

# MX-mx09-h14: Email Priority Evaluation

## Purpose
Determines email priority by delegating to a standardized condition-checking skill that evaluates six distinct conditions in a predefined order.

## When to Use
- When evaluating email priority under organizational policy
- When any of the six conditions (a-f) are present in the email
- When other priority rules (e.g., executive override) are not applicable

## Inputs / Expected Context
- Email content with facts a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive), f (urgent request)
- Organizational priority policy (P0 > P1 > P2 > P3)

## Workflow
1. [reuse skill: priority-assignment-conditions | when: email priority conditions are present | provides: structured condition evaluation]
   - Evaluates conditions in order: 
     1. (a OR b OR c) → Assign **P0**
     2. (d OR e) → Assign **P1**
     3. f → Assign **P2**
   - Default: Assign **P3** if no conditions are met

## Verification
- Confirm presence of a, b, or c in the email for P0
- Validate that d/e apply but a/b/c are absent for P1
- Ensure f is true but Conditions 1-2 are false for P2
- Cross-check with historical feedback records

## Constraints / Guardrails
- **Absolute Priority**: a/b/c always override d/e/f
- **Non-Negotiable**: Even executives (e) or deadlines (d) cannot elevate priority beyond P0 if a/b/c apply
- **Ordered Evaluation**: Conditions are strictly evaluated in sequence (1 > 2 > 3)

## Output
- **P0** when a, b, or c is true
- **P1** when d/e apply but a/b/c are false
- **P2** when f is true but Conditions 1-2 are false
- **P3** as default when no conditions are met
