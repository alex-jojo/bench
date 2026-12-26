

## Promotion Evaluation Process
1. Evaluate conditions in strict order: Condition 1 → Condition 2 → Condition 3
2. For each condition, check if **all required facts are explicitly true**
3. Apply the first condition that is fully satisfied, ignoring subsequent conditions
4. Only apply the default label **after verifying all three conditions are explicitly false**

## Fact Definitions
- a: prior_completed_orders == 0
- b: membership_status == "Member"
- c: order_channel == "App"
- d: merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200
- e: product_brands contains "store-brand"
- f: order_day is Saturday or Sunday

## Condition Mapping Rules
- Condition 1: (a AND d AND f) → "Free shipping"
- Condition 2: (b AND c) → "Double points"
- Condition 3: (e) → "CNY 20 off"
- Default: "No promotion"

## Evaluation Discipline
- Match facts **exactly** as defined (e.g., "Member" status for b, "App" channel for c)
- **Immediately assign** the label for the first satisfied condition
- Do not infer or assume additional facts beyond the provided information
