---
name: priority-p0-triggers
description: |
  Determines P0 priority by evaluating conditions through a shared priority assignment skill
---

# Priority P0 Trigger Skill

## Purpose
Identifies emails requiring immediate attention by leveraging a shared priority evaluation framework, prioritizing service failure, customer impact, or no workaround.

## When to Use
- When evaluating email priority under organizational policy
- When any of a (service failure), b (customer impact), or c (no workaround) is true
- When other conditions (d, e, f) exist but are secondary to a/b/c

## Inputs / Expected Context
- Email content with facts a, b, c, d, e, or f
- Organizational priority policy (P0 > P1 > P2 > P3)

## Workflow
1. **Evaluate Conditions**: [reuse skill: priority-assignment-conditions | when: conditions a-f are present | provides: structured priority evaluation]
2. **Check Condition 1**: If (a OR b OR c) is true → Assign **P0**
3. **Check Condition 2**: If (d OR e) is true but Condition 1 is false → Assign **P1**
4. **Check Condition 3**: If f is true but Conditions 1-2 are false → Assign **P1**
5. **Default**: If all conditions are false → Assign **P3**

## Verification
- Confirm presence of a, b, or c in the email
- Validate that other conditions (d, e, f) do not override the primary trigger
- Cross-check with historical feedback records

## Constraints / Guardrails
- **Absolute Priority**: a/b/c always override d/e/f
- **Non-Negotiable**: Even executives (e) or deadlines (d) cannot elevate priority beyond P0 if a/b/c apply
- **Reusability**: Delegates condition evaluation to shared skill for consistency

## Output
- **P0** when any of a, b, or c is true
- **P1** when d/e apply but a/b/c are false
- **P3** as default when no conditions are met
