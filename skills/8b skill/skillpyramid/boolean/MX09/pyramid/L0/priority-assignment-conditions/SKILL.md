---
name: priority-assignment-conditions
description: |
  Evaluates six email priority conditions (service failure, customer impact, no workaround, deadline, executive sender, urgent request) in order to assign P0-P3
---

# Priority Assignment Conditions Skill

## Purpose
Determines email priority by evaluating six distinct conditions in a predefined order, assigning P0-P3 based on the first true condition.

## When to Use
- When evaluating email priority under organizational policy
- When any of the six conditions (a-f) are present in the email
- When other priority rules (e.g., executive override) are not applicable

## Inputs / Expected Context
- Email content with facts a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive), f (urgent request)
- Organizational priority policy (P0 > P1 > P2 > P3)

## Workflow
1. **Check Condition 1**: If (a OR b OR c) is true → Assign **P0**
2. **Check Condition 2**: If (d OR e) is true but Condition 1 is false → Assign **P1**
3. **Check Condition 3**: If f is true but Conditions 1-2 are false → Assign **P2**
4. **Default**: If all conditions are false → Assign **P3**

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
