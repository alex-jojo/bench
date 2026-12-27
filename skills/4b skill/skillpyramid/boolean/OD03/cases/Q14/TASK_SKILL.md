# Promotion Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from the given options based on the order's attributes and condition evaluation order.

## Possible Strategies
Evaluate the three ordered conditions sequentially. Apply the first true condition's promotion; use default if all are false. The three conditions and default map to four options, with each of the six facts used exactly once.

## Retrieved Lessons
- **OD-od03-h14**: First-order (a) typically applies "Double points", but this is overridden if another condition is true first.
- **OD-od03-h15**: If d (subtotal ≥ 200) and e (store-brand item) are true, promotion is "Free shipping".
- **OD-od03-h04**: If d and e are true, promotion is "CNY 20 off" when a is also true, but this depends on condition order.

## Execution Checklist
1. **Check first-order status (a)**: True (prior_completed_orders = 0).  
   - If true, promotion is "Double points" unless another condition is evaluated first.  
   - However, in this case, d and e are true, which may override a if they are the first valid condition.

2. **Check subtotal and store-brand item (d and e)**:  
   - d = True (218 ≥ 200), e = True (store-brand item).  
   - If this condition is evaluated first, promotion is "CNY 20 off" (as per OD-od03-h04).  
   - If a is evaluated first, "Double points" would apply, but feedback indicates this is incorrect.

3. **Check weekend (f)**: False (order_day = "Wednesday").  
   - If this condition is true, promotion is "Free shipping".

4. **Default**: "No promotion" if all three conditions are false.

## Cautions
- Ensure condition facts are mutually exclusive and fully cover all six attributes.  
- The first true condition in the ordered sequence determines the promotion.  
- Feedback overrides any pre-assigned labels; verify with the environment.  
- If "Double points" is incorrect, prioritize conditions involving d and e (subtotal and store-brand item).

Current observations and environment feedback always override this skill.