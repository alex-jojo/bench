# Promotion Selection by Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate promotion based on the evaluation of three ordered conditions and a default. The first true condition determines the promotion.

## Possible Strategies
Evaluate the conditions in the order: **b (Membership status is "Member") → e (Order includes a store-brand item) → f (Order was placed on Saturday or Sunday)**. Apply the promotion associated with the first true condition. If all conditions are false, use the default "No promotion".

## Retrieved Lessons
- **OD-od12-h13**: Apply "CNY 20 off" when membership (b) and weekend (f) are true.  
- **OD-od12-h20**: Apply "Free shipping" when store-brand (e) and weekend (f) are true.  
- **OD-od12-h14**: Prioritize membership (b) over store-brand (e) in promotion evaluation.  

## Execution Checklist
1. **Check Membership Status (b)**:  
   - If `membership_status` is "Member" (true), apply **"CNY 20 off"**.  
2. **Check Store-Brand Item (e)**:  
   - If `product_brands` includes a store-brand item (true), apply **"Free shipping"**.  
3. **Check Weekend Order (f)**:  
   - If `order_day` is Saturday/Sunday (true), apply **"Free shipping"**.  
4. **Default**: If all conditions are false, apply **"No promotion"**.

## Cautions
- Conditions must follow the strict order: **b → e → f**.  
- "CNY 20 off" takes precedence over "Free shipping" if both b and e/f are true.  
- Ensure the input facts align with the condition definitions (e.g., "store-brand" vs. "store-brand item").  

Current observations and environment feedback always override this skill.