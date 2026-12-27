---
name: MX-mx10-h07
description: |
  **Skill:**
---

**Skill:**  
Determines email priority by delegating to the EmailPriorityEvaluator, which evaluates conditions in sequence. The priority is assigned based on the first true condition, with a default of P3 if none apply.

# MX-mx10-h07

## Purpose
Evaluate email priority by delegating to a standardized priority determination system that checks conditions in a defined order.

## When to Use
- When assessing email urgency based on service failure, customer impact, workaround availability, deadlines, executive involvement, or urgent requests.

## Inputs / Expected Context
- Email content containing conditions (a, b, c, d, e, f).
- Sender's role (executive or not).
- Presence of deadlines or urgent requests.

## Workflow
[reuse skill: EmailPriorityEvaluator | when: evaluating email priority | provides: priority determination based on conditions]

## Verification
- Confirm the EmailPriorityEvaluator is correctly evaluating conditions in the specified order (a → c → b → d → e → f).
- Ensure priority is assigned based on the first true condition.
- Validate default priority (P3) is applied when no conditions are met.

## Constraints / Guardrails
- Conditions must be evaluated in the specified order (a → c → b → d → e → f).
- Priority is determined by the first true condition, not subsequent ones.
- Default (P3) applies only when all conditions are false.

## Output
The priority level (P0, P1, P2, or P3) assigned to the email based on the evaluated conditions.
