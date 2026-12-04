---
name: promotion-application-logic
description: |
  **Abstract skill for evaluating promotion conditions in priority order**
---

# Promotion Application Logic

## Purpose
Define the structural pattern for selecting promotions by evaluating specific combinations of order facts (a-f) in a priority order, with a fallback to "No promotion" if no conditions are met.

## When to Use
When determining which promotion (Double points, CNY 20 off, Free shipping, or No promotion) applies based on a set of predefined conditions involving order facts (a-f).

## Inputs / Expected Context
- A set of six binary facts (a-f) about the order
- Three ordered conditions to evaluate
- A default promotion label ("No promotion")

## Workflow
1. Evaluate the first condition using one or more of the order facts (a-f). If true, apply the corresponding promotion label.
2. If the first condition is false, evaluate the second condition using different facts. If true, apply its promotion label.
3. If the second condition is false, evaluate the third condition. If true, apply its promotion label.
4. If all three conditions are false, apply the default "No promotion" label.

## Verification
Confirm that the selected promotion matches the first true condition in the priority order, or the default if no conditions are met.

## Constraints / Guardrails
- Each condition must use exactly one or more of the six facts (a-f)
- Conditions must be evaluated in the specified priority order
- The default "No promotion" is only used when all conditions are false
- No two conditions can use the same combination of facts

## Output
A promotion label selected based on the first true condition in priority order, or "No promotion" if no conditions apply.
