---
name: email-priority-evaluator
description: |
  Evaluates email priority based on service failure, business impact, workaround availability, deadline, executive sender, and urgent request conditions.
---

# Email Priority Evaluator

## Purpose
Determines the priority (P0-P3) of an email based on predefined conditions related to service failure, business impact, workaround availability, deadlines, executive senders, and urgent requests.

## When to Use
- When assessing the urgency of an email based on organizational policies
- When routing emails to appropriate teams or individuals
- When generating reports on email prioritization

## Inputs / Expected Context
- Email content with facts: service failure (a), business impact (b), no workaround (c), deadline (d), executive sender (e), urgent request (f)
- Organizational priority policy (P0-P3)

## Workflow
1. **Condition 1**: Check if (service failure AND business impact) OR no workaround is true. If true, assign **P0**.
2. **Condition 2**: If Condition 1 is false, check if (deadline AND executive sender) OR urgent request is true. If true, assign **P1**.
3. **Condition 3**: If Conditions 1 and 2 are false, check if executive sender OR urgent request is true. If true, assign **P2**.
4. **Default**: If all conditions are false, assign **P3**.

## Verification
- Confirm the email's facts match the evaluated conditions
- Validate the assigned priority against organizational policies
- Cross-check with historical email prioritization data

## Constraints / Guardrails
- Conditions must be evaluated in strict order (1 > 2 > 3)
- Priority mappings are fixed: P0 > P1 > P2 > P3
- No condition overrides the priority of a higher-numbered condition
- Deadline and urgent request conditions are secondary unless higher-priority conditions are false

## Output
- Priority level (P0, P1, P2, or P3) based on the evaluated conditions
