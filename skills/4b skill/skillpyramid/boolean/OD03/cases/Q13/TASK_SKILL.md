# Promotion Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion for an order by sequentially evaluating conditions and applying the first valid rule, or defaulting to "No promotion" if none apply.

## Possible Strategies
1. Check if the order meets the "CNY 20 off" condition (membership is "Member" and order via app).
2. Check if the order meets the "Free shipping" condition (store-brand item and subtotal ≥ CNY 200).
3. Check if the order meets the "Double points" condition (order on weekend or first order).
4. Default to "No promotion" if none of the above conditions are met.

## Retrieved Lessons
- **Condition-evaluation-framework**: Ensures conditions are checked in strict order, applying the first valid rule.
- **Condition-based-promotion-hierarchy**: Maps conditions to promotions and enforces a default fallback.

## Execution Checklist
- **Check condition 1**: Is the customer a "Member" (b) and placed the order via app (c)?  
  - **Current observation**: Membership is "Regular customer" (b is false), order via Website (c is false).  
  - **Result**: Condition 1 is false.  
- **Check condition 2**: Does the order include a store-brand item (e) and have a subtotal ≥ CNY 200 (d)?  
  - **Current observation**: Product brands are "Third-party brands only" (e is false), subtotal is 86 CNY (d is false).  
  - **Result**: Condition 2 is false.  
- **Check condition 3**: Is the order placed on Saturday/Sunday (f) or is it a first order (a)?  
  - **Current observation**: Order day is "Wednesday" (f is false), prior orders = 2 (a is false).  
  - **Result**: Condition 3 is false.  

## Cautions
- Conditions must be evaluated in the exact order specified (1 → 2 → 3).  
- The default "No promotion" is only applied when all three conditions are false.  
- Environment feedback always overrides this skill.  

Current observations and environment feedback always override this skill.