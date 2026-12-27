---
name: MX-mx10-h15
description: |
  **Skill:**
---

**Skill:**  
Determines the priority of an email by delegating to the EmailPriorityEvaluator skill, which evaluates conditions in order and assigns priority based on the first true condition or default.

# MX-mx10-h15

## Purpose
Evaluate email priority using the EmailPriorityEvaluator skill, which checks conditions in a predefined order to determine the highest priority level.

## When to Use
- When assessing email urgency based on service failure, customer impact, workaround availability, deadlines, executive involvement, or urgent requests.

## Inputs / Expected Context
- Email content containing conditions (a, b, c, d, e, f).
- Sender's role (executive or not).
- Presence of deadlines or urgent requests.

## Workflow
1. [reuse skill: EmailPriorityEvaluator when: conditions a, b, c, d, e, f are evaluated in order provides: priority determination based on first true condition or default]

## Verification
- Confirm that the EmailPriorityEvaluator is correctly delegated to handle condition checks.
- Validate that priority is assigned based on the first true condition or default as per the EmailPriorityEvaluator's logic.

## Constraints / Guardrails
- The EmailPriorityEvaluator must be used as the sole mechanism for evaluating conditions.
- Conditions must be evaluated in the specified order (a → c → b → d → e → f).
- Default priority (P3) applies only when all conditions are false.

## Output
The priority level (P0, P1, P2, or P3) assigned to the email based on the EmailPriorityEvaluator's evaluation of conditions.
