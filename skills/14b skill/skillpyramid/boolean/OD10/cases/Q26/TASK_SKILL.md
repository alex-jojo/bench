# Structured Promotion Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate promotions for an order based on predefined conditions involving customer status, order details, and purchase context.

## Possible Strategies
1. Parse the order details into six binary facts (a-f).
2. Evaluate three ordered conditions sequentially using logical combinations of the facts.
3. Apply the promotion mapped to the first true condition.
4. If all conditions are false, apply the default "No promotion".

## Retrieved Lessons
- **structured-promotion-evaluation**: Evaluate three ordered conditions using six facts (a-f) to determine promotions. Conditions must use all six facts without overlap, and the first true condition dictates the outcome.
- **structured-promotion-evaluation-pattern**: Define conditions using all six facts without overlap, ensuring evaluation order determines promotion priority. Promotions are mutually exclusive.
- **OD-od10-h02**: If `e` (store-brand item) and `f` (weekend order) are true, prioritize promotions tied to these factors (e.g., "CNY 20 off" or "Free shipping").
- **OD-od10-h09**: Conditions like `c AND d` (app order and subtotal ≥ CNY 200) may trigger promotions like "CNY 20 off".
- **OD-od10-h18**: If all conditions are false, default to "No promotion".

## Execution Checklist
1. **Parse Facts**:
   - a = false (prior orders = 2)
   - b = false (membership = "Regular customer")
   - c = true (order via App)
   - d = true (subtotal = CNY 218 ≥ 200)
   - e = true (includes store-brand item)
   - f = false (order on Wednesday)

2. **Evaluate Conditions**:
   - **Condition 1**: `a AND b` → false (a is false)
   - **Condition 2**: `c AND d` → true (c and d are true)
   - **Condition 3**: `e AND NOT f` → true (e is true, f is false)

3. **Apply Promotion**:
   - The first true condition is **Condition 2** (`c AND d`), which maps to **"CNY 20 off"** based on common promotion logic (e.g., discount for app orders with subtotal ≥ CNY 200).

4. **Default Handling**:
   - If all conditions were false, apply **"No promotion"**.

## Cautions
- Ensure the six facts are correctly mapped to the order details.
- Verify the condition evaluation order is strictly followed (e.g., `c AND d` must be evaluated before `e AND NOT f` if they are Conditions 2 and 3).
- Confirm that promotions are mutually exclusive and that the first true condition is applied.
- If the mapping of conditions to promotions is unclear, prioritize promotions tied to `c AND d` (app + subtotal ≥ 200) or `e AND NOT f` (store-brand item + non-weekend) based on context.

Current observations and environment feedback always override this skill.