# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Promotion selection using structured logical conditions based on order attributes.

## Possible Strategies
Evaluate three ordered conditions composed of the six facts (a-f), selecting the first true condition. If all are false, apply the default promotion.

## Retrieved Lessons
- **promotion-condition-evaluation**: Abstract pattern for evaluating ordered logical conditions to select the first applicable promotion with a fallback default.
- **OD-od06-h13**: When `d` (subtotal ≥ CNY 200) and `e` (store-brand item) are true, "CNY 20 off" applies.
- **OD-od06-h07**: If the order was placed via the app (`c`) and the subtotal is ≥ CNY 200 (`d`), apply "Free shipping".
- **OD-od06-h20**: If the order was placed via the app (`c`) and includes a store-brand item (`e`), apply "Free shipping".

## Execution Checklist
1. **Parse order facts**:
   - `a`: Prior completed orders = 0 → **true** (first order)
   - `b`: Membership status = "Regular customer" → **false**
   - `c`: Order channel = "App" → **true**
   - `d`: Subtotal ≥ CNY 200 → **true** (218)
   - `e`: Includes store-brand item → **true**
   - `f`: Order day = "Wednesday" → **false**

2. **Evaluate conditions in order**:
   - **Condition 1**: `f` (weekend) → **false** (order on Wednesday)
   - **Condition 2**: `c` AND `d` (App + subtotal ≥ 200) → **true** (app + 218)
   - **Condition 3**: `d` AND `e` (subtotal ≥ 200 + store-brand item) → **true** (218 + store-brand item)

3. **Apply the first true condition**:
   - **Condition 2** (`c` AND `d`) is **true** and maps to **"Free shipping"** based on retrieved skill OD-od06-h07.
   - Even though Condition 3 (`d` AND `e`) is also true, it is **not evaluated** because Condition 2 is the first true condition.

4. **Default promotion**:
   - Only used if all three conditions are false.

## Cautions
- **Order of conditions is critical** – earlier conditions override later ones.
- **Each fact is used exactly once** across the three conditions (e.g., `d` cannot appear in multiple conditions).
- **Environment feedback overrides** this skill if conflicting evidence emerges.

Current observations and environment feedback always override this skill.