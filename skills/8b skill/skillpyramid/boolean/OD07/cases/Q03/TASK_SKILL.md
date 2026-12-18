# Promotion Selection Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion by evaluating conditions in a specified order, applying the first true condition's associated promotion, and defaulting to "No promotion" if none apply.

## Possible Strategies
1. Evaluate the three conditions in the order: **a (first order)**, **d (subtotal ≥ CNY 200)**, **e (store-brand item)**.
2. Use historical validation patterns to map conditions to promotions:
   - **d (subtotal ≥ CNY 200)** → "CNY 20 off" (confirmed by OD-od07-h02 and OD-od07-h20).
   - **e (store-brand item)** → "Free shipping" (inferred from OD-od07-h14).
   - **a (first order)** → "Double points" (unconfirmed but possible).
3. If all conditions are false, default to "No promotion".

## Retrieved Lessons
- **OD-od07-h02**: Subtotal ≥ CNY 200 (d) maps to "CNY 20 off".
- **OD-od07-h20**: Incorrect "Double points" submission rules it out, confirming "CNY 20 off" for d.
- **OD-od07-h14**: Store-brand item (e) and weekend (f) conditions may trigger "Free shipping".
- **promotion-selection-logic**: Conditions must be evaluated in fixed order, with "CNY 20 off" prioritized for d.

## Execution Checklist
1. **Check condition order**: Evaluate **a**, **d**, **e** in sequence.
2. **Verify facts**:
   - **a (first order)**: True (prior_completed_orders = 0).
   - **d (subtotal ≥ CNY 200)**: True (218 ≥ 200).
   - **e (store-brand item)**: True (product_brands = "Includes a store-brand item").
3. **Map first true condition**:
   - **a is true**: Consider "Double points" (unconfirmed).
   - **d is true**: Confirm "CNY 20 off" (highest priority based on feedback).
   - **e is true**: Consider "Free shipping" (inferred but secondary).
4. **Apply default**: If all false, select "No promotion".

## Cautions
- Assumes condition-to-promotion mappings are consistent (e.g., d → "CNY 20 off").
- Prioritize **d** over other conditions due to strong historical validation.
- Avoid assuming "Double points" unless explicitly linked to a or b.
- "Free shipping" is plausible for e but less confirmed than d.

Current observations and environment feedback always override this skill.