# Promotion Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three ordered conditions based on six defined facts (a-f) to determine the applicable promotion from four options: "Double points", "CNY 20 off", "Free shipping", or "No promotion".

## Possible Strategies
1. Parse order metadata into the six defined facts (a-f)
2. Evaluate conditions in sequence using fact truth values
3. Select the first applicable promotion from conditions or default

## Retrieved Lessons
- **OD-od10-h15** indicates that if a (first order) and d (subtotal ≥ CNY 200) are true, "Double points" applies. However, in this case, a is false.
- **OD-od10-h03** confirms that if e (store-brand item) and d (subtotal ≥ CNY 200) are true, "CNY 20 off" applies.
- **OD-od10-h08** suggests that conditions may involve combinations like b (membership) + d, c (app) + e, or f (weekend) + a.

## Execution Checklist
1. **Parse Facts:**
   - a: false (prior_completed_orders = 2)
   - b: false (membership_status = "Regular customer")
   - c: true (order_channel = "App")
   - d: true (merchandise_subtotal_cny_before_discounts_excluding_shipping = 218)
   - e: true (product_brands = "Includes a store-brand item")
   - f: true (order_day = "Saturday")

2. **Evaluate Conditions in Order:**
   - **Condition 1:** e AND d → true (store-brand item and subtotal ≥ CNY 200). If this maps to "CNY 20 off", apply it.
   - **Condition 2:** c OR e → true (app order or store-brand item). If this maps to "Free shipping", apply it.
   - **Condition 3:** f AND b → false (Saturday and membership status false). If this maps to "Double points", skip as false.

3. **Select First True Condition:**
   - If Condition 1 is true, apply "CNY 20 off".
   - If Condition 1 is false, check Condition 2. If true, apply "Free shipping".
   - If all conditions are false, apply default "No promotion".

## Cautions
- Ensure conditions are evaluated in strict sequence.
- Verify that each fact is used exactly once across the three conditions.
- The default "No promotion" only applies if all three conditions are false.
- Retrieved skills suggest that e AND d may map to "CNY 20 off", but this depends on the exact condition definitions.

Current observations and environment feedback always override this skill.