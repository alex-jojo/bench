# Evaluate Promotion Eligibility

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion label ("Double points", "CNY 20 off", "Free shipping", or "No promotion") based on the six defined facts (a-f) and ordered condition evaluation rules.

## Possible Strategies
1. Map order attributes to the six facts (a-f)
2. Evaluate three ordered conditions using fact combinations
3. Apply the first true condition to select a promotion
4. Default to "No promotion" if all conditions fail

## Retrieved Lessons
- **check-merchandise-subtotal-for-cny20-off**: Verify if merchandise subtotal meets CNY 200 threshold for promotion eligibility
- **OD-od11-h16**: Evaluate interactions between membership status, app usage, weekend placement, and store-brand items
- **OD-od11-h10**: Handle first-time non-member website orders with store-brand items
- **OD-od11-h15**: Ensure store-brand item presence is checked before other conditions

## Execution Checklist
1. **Parse order attributes**:
   - a = (prior_completed_orders == 0) → false (2 prior orders)
   - b = (membership_status == "Member") → false ("Regular customer")
   - c = (order_channel == "app") → false ("Website")
   - d = (merchandise_subtotal ≥ 200 CNY) → true (218 CNY)
   - e = (includes store-brand item) → true
   - f = (order_day is Saturday/Sunday) → false ("Wednesday")

2. **Evaluate conditions in order**:
   - **Condition 1**: (b AND c) → "CNY 20 off"  
     → b=false, c=false → condition false
   - **Condition 2**: (a AND d) → "CNY 20 off"  
     → a=false, d=true → condition false
   - **Condition 3**: (e AND f) → "Free shipping"  
     → e=true, f=false → condition false

3. **Apply default**: All conditions false → "No promotion"

## Cautions
- "Regular customer" explicitly negates membership status (b=false)
- Website orders (c=false) block app-specific promotions
- Weekend definition strictly includes Saturday/Sunday only
- Each fact (a-f) must be used exactly once across conditions
- Order of condition evaluation is critical (first true condition wins)

Current observations and environment feedback always override this skill.