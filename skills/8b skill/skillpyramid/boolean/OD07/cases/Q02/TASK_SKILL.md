# Promotion Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the applicable promotion by evaluating three ordered conditions in sequence. Apply the first true condition's associated promotion. If all conditions are false, apply the default "No promotion".

## Possible Strategies
1. **Evaluate Conditions in Order**: Check conditions in the specified sequence (a, b, c, d, e, f) to find the first true condition.
2. **Map Conditions to Promotions**: Use inferred mappings from historical data (e.g., store-brand items + weekend → Free shipping, subtotal ≥ CNY 200 → CNY 20 off).
3. **Default to No Promotion**: If no conditions are met, apply "No promotion".

## Retrieved Lessons
- **OD-od07-h14**: Store-brand items (e) and weekend orders (f) → Free shipping.
- **OD-od07-h20**: Subtotal ≥ CNY 200 (d) → CNY 20 off.
- **OD-od07-h09**: Weekend orders (f) → CNY 20 off.
- **promotion-selection-logic**: Conditions are evaluated in a fixed order, with the first true condition determining the promotion.

## Execution Checklist
- **Check Condition Order**: Evaluate conditions in the sequence: a, b, c, d, e, f.
- **Identify True Conditions**: 
  - a: First order? (False)
  - b: Membership is "Member"? (False)
  - c: Placed through the app? (True)
  - d: Subtotal ≥ CNY 200? (False)
  - e: Includes store-brand item? (True)
  - f: Placed on weekend? (False)
- **Map to Promotion**:
  - If **e (store-brand)** is true, apply **Free shipping** (based on OD-od07-h14).
  - If **c (app)** is true, check if other conditions override it.
  - If no conditions are true, apply **No promotion**.

## Cautions
- **Condition Overlap**: Store-brand (e) and weekend (f) may overlap with other promotions.
- **Default Rule**: "No promotion" applies only if all conditions are false.
- **Feedback Dependency**: Historical data suggests promotions like "Free shipping" for store-brand items, but confirm with current observation.

Current observations and environment feedback always override this skill.