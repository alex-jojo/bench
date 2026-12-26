# Condition-Based Promotion Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct promotion based on order conditions evaluated in sequence, prioritizing the first true condition.

## Possible Strategies
1. Check if the order meets condition `d` (subtotal ≥ CNY 200). If true, apply "CNY 20 off".
2. If `d` is false, check if the order includes a store-brand item (`e`) and was placed on a weekend (`f`). If both are true, apply "Double points".
3. If `e` and `f` are false, check if the order was placed via the app (`c`). If true and includes a store-brand item (`e`), apply "Free shipping".
4. If none of the conditions are true, default to "No promotion".

## Retrieved Lessons
- **OD-od02-h10**: Applies "CNY 20 off" when the subtotal meets condition `d` (≥ CNY 200).
- **OD-od02-h11**: Applies "Double points" when the order includes a store-brand item (`e`) and was placed on a weekend (`f`).
- **OD-od02-h12**: Applies "Free shipping" when the order is placed via the app (`c`) and includes a store-brand item (`e`).
- **Condition-based-promotion-assignment**: Ensures conditions are evaluated in sequence (`a → b → c → d → e → f`) and the first true condition determines the promotion.

## Execution Checklist
1. **Check condition `d` (subtotal ≥ CNY 200)**:  
   - Current subtotal: CNY 218 (≥ 200 → **true**).  
   - Apply "CNY 20 off" promotion.  
2. **If `d` is false**, check condition `e` (store-brand item):  
   - Current product brands: "Third-party brands only" → `e` is **false**.  
3. **If `e` is false**, check condition `f` (weekend):  
   - Current order day: "Saturday" → `f` is **true**.  
   - However, `e` is false, so "Double points" does not apply.  
4. **If `f` is false**, check condition `c` (app placement):  
   - Current order channel: "Website" → `c` is **false**.  
5. **If all conditions are false**, default to "No promotion".

## Cautions
- Ensure each fact is used exactly once across conditions.  
- Conditions must be evaluated in the specified order (`a → b → c → d → e → f`).  
- If the order includes a store-brand item (`e`) but was placed on a weekend (`f`), "Double points" applies.  
- If the order meets `d` (subtotal ≥ 200) but lacks `e` (store-brand item), "CNY 20 off" is the correct promotion.  
- The current order meets `d` (subtotal ≥ 200) and `f` (weekend), but `e` is false, so "CNY 20 off" is the first valid condition.  

Current observations and environment feedback always override this skill.