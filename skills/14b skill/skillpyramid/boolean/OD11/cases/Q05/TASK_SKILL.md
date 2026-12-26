# Promotion Evaluation for Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three ordered conditions using facts a-f to select from four promotion options, prioritizing the first true condition.

## Possible Strategies
1. Parse the order facts into boolean values for a-f
2. Evaluate conditions in fixed order: 
   - Condition 1: e (store-brand item)
   - Condition 2: c AND d (app + subtotal ≥ CNY200)
   - Condition 3: e AND f (store-brand item + weekend)
3. Apply the first true condition's associated promotion
4. Default to "No promotion" if all conditions are false

## Retrieved Lessons
- Free shipping applies when condition 2 (c AND d) is true (OD-od11-h09)
- CNY20 off applies when condition 1 (e) is true (OD-od11-h05)
- Condition evaluation order is critical for correct promotion selection (promotion-condition-evaluation)

## Execution Checklist
1. Confirm order facts:
   - a: false (prior orders = 2)
   - b: false (membership = "Regular customer")
   - c: true (order channel = "App")
   - d: true (subtotal = CNY218)
   - e: true (includes store-brand item)
   - f: true (order day = Saturday)
2. Evaluate conditions in order:
   - Condition 1: e = true → apply "CNY 20 off"
   - (Do not evaluate subsequent conditions if first condition is true)
3. Select promotion label from allowed_values_for_label

## Cautions
- Condition evaluation order is critical (e must be checked first)
- Membership status "Regular customer" explicitly negates fact b
- All six facts must be used exactly once across conditions
- Do not assume condition mappings not explicitly stated in retrieved skills

Current observations and environment feedback always override this skill.