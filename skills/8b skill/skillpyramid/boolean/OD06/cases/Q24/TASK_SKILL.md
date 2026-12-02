# Promotion Selection Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate promotion based on ordered conditions using shared evaluation logic. This skill applies the default promotion when all conditions are false.

## Possible Strategies
Evaluate the three ordered conditions (e, f, d) in sequence. If any condition is true, apply the corresponding promotion. If all are false, use the default "No promotion".

## Retrieved Lessons
- **od-od06-h15**: Conditions are evaluated in order e (store-brand item) → f (Saturday) → d (subtotal ≥ CNY 200). If e is true → "Free shipping"; if f is true → "Double points"; if d is true → "Double points".
- **od-od06-h09**: If all conditions are false, apply the default "No promotion".

## Execution Checklist
1. **Check condition e (store-brand item)**:  
   - Fact: `product_brands` is "Third-party brands only" → **e is false**.
2. **Check condition f (Saturday)**:  
   - Fact: `order_day` is "Saturday" → **f is true**.  
   - Apply promotion: **"Double points"** (per od-od06-h15).
3. **If e or f are false, check condition d (subtotal ≥ CNY 200)**:  
   - Fact: `merchandise_subtotal_cny_before_discounts_excluding_shipping` is 86 → **d is false**.
4. **If all conditions are false, apply default**:  
   - Default promotion: **"No promotion"**.

## Cautions
- Conditions must be evaluated in the exact order: **e → f → d**.
- "CNY 20 off" is explicitly excluded per feedback.
- Ensure the six facts (a, b, c, d, e, f) are used exactly once across conditions.

Current observations and environment feedback always override this skill.