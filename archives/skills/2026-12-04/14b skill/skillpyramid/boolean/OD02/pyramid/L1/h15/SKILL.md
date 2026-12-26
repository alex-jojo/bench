---
name: OD-od02-h15
description: |
  Skill Induction for Instance H15 with subtotal check reuse
---

# Skill Induction for Instance H15

## Purpose
Determine applicable promotion based on order facts while reusing subtotal threshold verification

## When to Use
When analyzing promotion eligibility for orders with specific fact patterns (a, c, f true)

## Inputs / Expected Context
- True facts: a (first order), c (app), f (weekend)
- False facts: b (not Member), d (subtotal < 200), e (no store-brand item)
- Access to promotion evaluation framework

## Workflow
1. Confirm true facts a (first order), c (app), and f (weekend)
2. [reuse skill: check-subtotal-for-cny20-off | when: evaluating CNY 20 off eligibility | provides: verify subtotal threshold]
3. Since fact d is false (subtotal < CNY 200), CNY 20 off does not apply
4. Consider alternative promotions: "Free shipping" (linked to fact f) or "Double points" (linked to facts a/c)
5. Rule out "No promotion" based on feedback validation

## Verification
- Confirm fact d is false through subtotal check
- Validate that reuse reference correctly identifies CNY 20 off ineligibility
- Ensure promotion alternatives align with fact patterns (a/c/f)

## Constraints / Guardrails
- Only applies to orders with a, c, f true and d false
- Reuse reference must not override other promotion logic
- Maintains ambiguity about exact condition-label mapping

## Output
Promotion determination based on fact patterns and verified subtotal threshold
