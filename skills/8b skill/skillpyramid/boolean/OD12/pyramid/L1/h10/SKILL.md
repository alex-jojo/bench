---
name: OD-od12-h10
description: |
  Apply promotion rules based on sequential condition evaluation, prioritizing "Double points" when the customer has no prior orders (a = true).
---

# Promotion Rule Application for First Orders

## Purpose
Determine promotions by evaluating conditions in sequence, prioritizing "Double points" when the customer has no prior orders (a = true).

## When to Use
When applying promotion logic for customers with no prior orders (a = true) and evaluating conditions in a predefined order.

## Inputs / Expected Context
- A set of six facts (a-f) with boolean values.
- Predefined condition order: [a, b, c, d, e, f].
- Default promotion: "No promotion".

## Workflow
1. [reuse skill: condition-evaluation-in-order | when: checking conditions in sequence | provides: first true condition identifier]
2. If the first true condition identifier is **a**, return "Double points".
3. If no conditions are met, return "No promotion".

## Verification
Confirm "Double points" is returned when a = true and is the first true condition in the sequence. Verify "No promotion" is returned when no conditions are met.

## Constraints / Guardrails
- Relies on Condition-Evaluation-In-Order to identify the first true condition.
- Only evaluates conditions in the predefined order.
- Does not override "Double points" with other promotions when a = true.
- Requires exact condition order matching the shared skill.

## Output
"Double points" if a = true and is the first true condition; otherwise, "No promotion".
