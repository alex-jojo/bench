---
name: od-od12-h06
description: |
  Applies promotions for first-time customers using sequential condition evaluation.
---

# Promotion for First-Time Customers

## Purpose
Identify promotions for first-time customers (a = true) by evaluating conditions in sequence.

## When to Use
When assessing promotions for customers with a = true, prioritizing their first-order status over other conditions.

## Inputs / Expected Context
- Customer order facts: a (first order), b (member), c (app), d (subtotal ≥200), e (store-brand), f (weekend).
- Predefined condition order: a → d → e → f → b → c.

## Workflow
[reuse skill: condition-evaluation-in-order | when: a = true | provides: first true condition result]
1. Evaluate conditions in order: a → d → e → f → b → c.
2. If the result is 'a', apply "Double points".
3. If the result is 'd', apply "CNY 20 off".
4. Default to "No promotion".

## Verification
Confirm "Double points" is selected when a = true, and other promotions are overridden by higher-priority conditions.

## Constraints / Guardrails
- a = true takes precedence over all other conditions.
- Feedback invalidates "CNY 20 off" for this instance but does not confirm "Double points" as the sole valid mapping.

## Output
"Double points" if a = true, "CNY 20 off" if a = false but d = true, or "No promotion" if all conditions fail.
