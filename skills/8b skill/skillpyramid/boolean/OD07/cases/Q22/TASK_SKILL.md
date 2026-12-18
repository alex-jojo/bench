# Promotion Selection Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on the first true condition from a set of ordered rules, or use the default if no conditions apply.

## Possible Strategies
1. Evaluate conditions in the specified order.
2. Apply the first true condition's promotion.
3. Use "No promotion" as default if all conditions are false.

## Retrieved Lessons
- **OD-od07-h09**: Saturday orders (f) → "CNY 20 off" (confirmed by correct feedback).
- **OD-od07-h14**: Store-brand (e) + Saturday (f) → "Free shipping" (inferred from feedback).
- **OD-od07-h19**: Saturday (f) → "Free shipping" (confirmed by correct feedback).
- **OD-od07-h02**: Subtotal ≥ CNY 200 (d) → "CNY 20 off" (inferred from feedback).
- **OD-od07-h10**: First order (a) → "Double points" (confirmed by correct feedback).

## Execution Checklist
1. **Check order day (f)**: If true, apply "CNY 20 off" (OD-od07-h09) or "Free shipping" (OD-od07-h19).
2. **Check store-brand (e)**: If true, apply "Free shipping" (OD-od07-h14) if Saturday (f) is also true.
3. **Check subtotal (d)**: If true, apply "CNY 20 off" (OD-od07-h02).
4. **Check first order (a)**: If true, apply "Double points" (OD-od07-h10).
5. **Default**: If no conditions are true, select "No promotion".

## Cautions
- Conditions are evaluated in a specific order (unknown exact sequence).
- Multiple facts may map to the same promotion.
- Feedback only confirms submitted labels, not full mapping.
- Prioritize checking Saturday (f) and store-brand (e) due to strong correlations with "Free shipping".
- Avoid assuming "Double points" unless first order (a) is explicitly true.