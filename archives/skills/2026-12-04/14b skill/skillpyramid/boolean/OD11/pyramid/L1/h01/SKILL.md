---
name: OD-od11-h01
description: |
  **Skill for Future Cases:**
---

# Evaluate Promotion Eligibility for Member App Order with Store-Brand Item

## Purpose
Determine the correct promotion label when a Member places an app-order containing a store-brand item, but with subtotal below CNY 200 and no weekend placement

## When to Use
When analyzing orders that meet: Member (b) + app-order (c) + store-brand item (e), but fail d (subtotal < CNY 200), ¬a (not first order), and ¬f (not weekend)

## Inputs / Expected Context
- Order facts: b (Member), c (app-order), e (store-brand item), ¬d (subtotal < CNY 200), ¬a (not first order), ¬f (not weekend)
- [reuse skill: check-merchandise-subtotal-for-cny20-off | when: evaluating d | provides: subtotal ≥ CNY 200 check]

## Workflow
1. Confirm order facts match b (Member), c (app-order), and e (store-brand item)
2. [reuse skill: check-merchandise-subtotal-for-cny20-off | when: evaluating d | provides: subtotal ≥ CNY 200 check]
3. Verify ¬d (subtotal < CNY 200) is true
4. Confirm ¬a (not first order) and ¬f (not weekend) are true
5. Since all three conditions (a, d, f) are false, apply default "No promotion"

## Verification
- Confirm b, c, e are true
- Confirm reuse reference returns false for d
- Validate ¬a and ¬f are true
- Ensure default "No promotion" is correctly applied

## Constraints / Guardrails
- Only applies when b, c, e are true and a, d, f are false
- Requires correct implementation of [check-merchandise-subtotal-for-cny20-off]
- Does not consider other promotion conditions outside this specific context

## Output
"Default applies: No promotion" with verification of all negative conditions
