---
name: Promotion-Evaluation-Workflow
description: |
  Abstract pattern for promotion selection using ordered conditions with OR logic and a default fallback.
---

# Promotion-Evaluation-Workflow

## Purpose
Determine the applicable promotion by sequentially evaluating conditions with OR logic, using a default fallback when all conditions fail.

## When to Use
When selecting promotions based on three ordered conditions, each combining two facts with OR logic, and a default fallback option.

## Inputs / Expected Context
- Six distinct facts: a (first order), b (membership), c (app), d (subtotal ≥200), e (store-brand item), f (Saturday).
- Three conditions structured as (a OR b) → "Double points", (c OR d) → "CNY 20 off", (e OR f) → "Free shipping".
- A default option "No promotion" if all conditions fail.

## Workflow
1. Evaluate condition 1: Check if (a OR b) is true. If true, apply "Double points".
2. If condition 1 fails, evaluate condition 2: Check if (c OR d) is true. If true, apply "CNY 20 off".
3. If condition 2 fails, evaluate condition 3: Check if (e OR f) is true. If true, apply "Free shipping".
4. If all conditions fail, apply the default "No promotion".

## Verification
Confirm that:
- Conditions are evaluated in sequence.
- Each fact is used exactly once across conditions.
- The first true condition determines the promotion.
- The default applies only when all conditions are explicitly false.

## Constraints / Guardrails
- Conditions must be evaluated in the specified order.
- Each fact (a, b, c, d, e, f) must appear exactly once across conditions.
- No condition may reuse a fact from another condition.
- The default fallback is only used when all conditions are explicitly false.

## Output
The applicable promotion label: "Double points", "CNY 20 off", "Free shipping", or "No promotion".
