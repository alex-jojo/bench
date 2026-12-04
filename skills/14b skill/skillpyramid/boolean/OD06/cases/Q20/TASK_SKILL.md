# Promotion Evaluation Checklist

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate conditional promotion eligibility for an order based on six facts and three prioritized conditions, selecting from four allowed labels

## Possible Strategies
1. Identify which of the six facts (a-f) apply to the current order
2. Evaluate three prioritized conditions in sequence using the shared framework
3. Select the first matching promotion from the conditions
4. Apply the default "No promotion" if no conditions match

## Retrieved Lessons
- Free shipping requires subtotal ≥200 AND store-brand item (OD-od06-h12)
- App placement and store-brand items trigger free shipping (free-shipping-for-app-store-brand)
- First-order app customers without store-brand items or sufficient subtotal get no promotion (OD-od06-h04)

## Execution Checklist
1. Verify the six facts for the current order:
   - a: false (prior completed orders = 2)
   - b: false (membership status = "Regular customer")
   - c: true (order_channel = "App")
   - d: false (subtotal = 86 < 200)
   - e: false (product brands = "Third-party brands only")
   - f: false (order_day = "Wednesday")

2. Evaluate conditions in priority order:
   - Condition 1: (d AND e) → "Free shipping" (both false)
   - Condition 2: (b AND d AND e) → "CNY 20 off" (b, d, e all false)
   - Condition 3: (a AND d AND e) → "Double points" (a, d, e all false)

3. Since all three conditions are false, apply the default promotion label "No promotion"

## Cautions
- Must strictly follow condition evaluation order
- Default promotion is only applied when all conditions fail
- Facts are mutually exclusive across conditions

Current observations and environment feedback always override this skill.