# Promotion Selector with Sequential Condition Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from [Double points, CNY 20 off, Free shipping, No promotion] by evaluating order conditions in sequence.

## Possible Strategies
1. Check if (store-brand item **and** subtotal ≥ CNY 200) → apply "CNY 20 off"
2. If not, check if (app order **or** weekend order) → apply "Free shipping"
3. If not, check if (member **and** first order) → apply "Double points"
4. Default to "No promotion" if all conditions fail

## Retrieved Lessons
- Use e (store-brand) and d (subtotal ≥200) for "CNY 20 off" (from od-od10-h03)
- Prioritize store-brand and subtotal checks before other conditions (from od-od10-h02)
- Ensure conditions are evaluated in strict order (from od-od10-h18)

## Execution Checklist
1. Verify order includes store-brand item (e) and subtotal ≥ CNY 200 (d)
   - Both are true (product_brands: "Includes a store-brand item", subtotal: 218)
2. Confirm conditions are evaluated in order:
   - First: e AND d → "CNY 20 off"
   - Second: f (Saturday) → "Free shipping"
   - Third: a (first order) AND b (member) → "Double points"
3. Default to "No promotion" only if all conditions fail
4. Select first true condition's promotion

## Cautions
- Conditions must be evaluated in the exact order specified
- Ensure no overlapping fact usage between conditions
- Verify subtotal is calculated before discounts and excludes shipping
- Confirm membership status is "Member" for "Double points" eligibility

Current observations and environment feedback always override this skill.