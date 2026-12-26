# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Rule-based promotion selection using six structured facts (a-f) with three prioritized conditions and a default fallback

## Possible Strategies
Evaluate conditions in priority order (1st, 2nd, 3rd) using the six structured facts (a-f). Apply the first matching condition or default if none match.

## Retrieved Lessons
- promotion-condition-evaluation-framework: Hierarchical promotion assignment system using six structured facts (a-f) with three prioritized conditions and a default fallback
- OD-od08-h12: Promotion evaluation with prioritized conditions where e (store-brand item) OR f (weekend order) triggers "Free shipping"
- OD-od08-h01: Condition c (App order) AND e (store-brand item) triggers "CNY 20 off" when other conditions are false

## Execution Checklist
1. **Parse facts**:
   - a: False (prior orders = 2)
   - b: False (status = "Regular customer")
   - c: True (order_channel = "App")
   - d: False (subtotal = 86 < 200)
   - e: True (product_brands = "Includes a store-brand item")
   - f: True (order_day = "Saturday")

2. **Evaluate conditions in priority order**:
   - **Condition 1**: e OR f → "Free shipping" (both facts true)
   - **Condition 2**: c AND e → "CNY 20 off" (only evaluated if Condition 1 is false)
   - **Condition 3**: d AND b → "Double points" (only evaluated if Conditions 1-2 are false)

3. **Apply first matching condition**:
   - Condition 1 (e OR f) is true → "Free shipping" applies

4. **Default fallback**:
   - If all conditions are false, apply "No promotion"

## Cautions
- Ensure all six facts are used exactly once across conditions
- Maintain strict condition evaluation order (Condition 1 > Condition 2 > Condition 3)
- Handle membership status as "Member" vs "Regular customer" explicitly
- Verify that the current environment's condition ordering aligns with the prioritization in this skill

Current observations and environment feedback always override this skill.