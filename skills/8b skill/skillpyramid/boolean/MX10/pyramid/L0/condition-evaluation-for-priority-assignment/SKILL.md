---
name: condition-evaluation-for-priority-assignment
description: |
  Evaluates six conditions in sequence to determine email priority based on organizational policy.
---

# Condition Evaluation for Priority Assignment

## Purpose
Determines email priority (P0-P3) by evaluating service failure, customer impact, workaround availability, deadlines, executive status, and urgent requests in a defined order.

## When to Use
- When assessing email urgency based on structured conditions
- When prioritizing tasks according to organizational policies

## Inputs / Expected Context
- Email content with potential conditions (a, b, c, d, e, f)
- Priority levels (P0-P3) as defined by policy

## Workflow
1. Check if service failure (a) is reported. If true, assign P0.
2. If a is false, check if customer business is affected (b). If true, assign P1.
3. If b is false, check if no workaround exists (c). If true, assign P2.
4. If c is false, check if a deadline (d) is stated. If true, assign P1.
5. If d is false, check if sender is executive (e). If true, assign P2.
6. If e is false, check if urgent action is requested (f). If true, assign P2.
7. If all conditions are false, default to P3.

## Verification
- Confirm priority aligns with first true condition in evaluation order
- Validate default P3 when all conditions are false

## Constraints / Guardrails
- Conditions must be evaluated in strict order (a → b → c → d → e → f)
- Deadline (d) and urgent request (f) only override if earlier conditions are false
- Executive status (e) and urgent request (f) do not override service failure (a)

## Output
- Priority level (P0, P1, P2, or P3) based on condition evaluation

[reuse skill: condition-evaluation-for-priority-assignment | when: email priority evaluation | provides: structured condition assessment]
