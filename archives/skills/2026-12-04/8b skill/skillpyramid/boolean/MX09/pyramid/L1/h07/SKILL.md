---
name: mx-mx09-h07
description: |
  Determines email priority based on service failure, customer impact, and deadline conditions
---

# Email Priority Evaluation Skill

## Purpose
Assigns email priority (P0-P3) by evaluating service failure, customer impact, and deadline conditions using standardized logic.

## When to Use
- When assessing email urgency based on organizational policy
- When service failure (a), customer impact (b), or deadline (d) are present
- When other priority rules (e.g., executive override) are not applicable

## Inputs / Expected Context
- Email content with facts a (service failure), b (customer impact), d (deadline)
- Organizational priority policy (P0 > P1 > P2 > P3)

## Workflow
1. [reuse skill: priority-assignment-conditions | when: a/b/c/d/e/f | provides: structured priority evaluation]
2. If (a OR b OR c) is true → Assign **P0**
3. Else if (d OR e) is true → Assign **P1**
4. Else if f is true → Assign **P2**
5. Else → Assign **P3**

## Verification
- Confirm presence of a, b, or c in the email for P0
- Validate that d/e apply but a/b/c are absent for P1
- Ensure f is true but other conditions are false for P2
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
