# Promotion Selection Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion by evaluating order conditions in sequence and mapping to the correct promotion label.

## Possible Strategies
Evaluate the three ordered conditions (a, e, f) in sequence. Use the first true condition to select the promotion. If all three are false, apply "No promotion".

## Retrieved Lessons
- **Condition a (First Order)**: If the customer has no prior orders (a = true), the promotion is "Double points".
- **Condition e (Store-Brand Item)**: Store-brand items (e = true) may trigger promotions, but only if conditions a or f are false.
- **Condition f (Weekend Order)**: Orders placed on weekends (f = true) may trigger "Free shipping" or "CNY 20 off", but only if a and e are false.

## Execution Checklist
1. **Check Condition a**: Verify if the order is a first-time purchase (prior_completed_orders = 0).  
   - If true, apply "Double points" and stop evaluation.  
2. **Check Condition e**: Confirm if the order includes a store-brand item (product_brands = "Includes a store-brand item").  
   - If true, evaluate "CNY 20 off" or "Free shipping" based on other conditions.  
3. **Check Condition f**: Confirm if the order was placed on a weekend (order_day = "Saturday").  
   - If true, evaluate "Free shipping" or "CNY 20 off".  
4. **Default**: If all conditions are false, apply "No promotion".

## Cautions
- Condition order is critical; incorrect mapping between facts and labels may lead to errors.  
- Subtotal thresholds (d) and membership status (b) are not applicable in this instance.  
- Feedback invalidates "No promotion", so prioritize conditions a, e, and f.  
Current observations and environment feedback always override this skill.