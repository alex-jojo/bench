# Promotion Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Rule-based classification of promotions based on order facts (a-f) and priority conditions

## Possible Strategies
Evaluate conditions in priority order using given facts, apply first matching promotion, default to no promotion if none match

## Retrieved Lessons
- promotion-application-logic: Abstract promotion evaluation framework emphasizing condition priority order
- OD-od03-h07: Fact pattern matching showing that "Double points" requires store-brand item (e) even when other conditions (a and c) are met
- OD-od03-h20: Promotion logic showing that "CNY 20 off" requires both subtotal ≥ CNY 200 (d) and store-brand item (e)

## Execution Checklist
1. Check if condition 1 (likely c AND e) is true: 
   - Order placed through app (c=true)
   - Includes store-brand item (e=true)
   - If true, apply "Double points"

2. If condition 1 is false, check condition 2 (likely d OR f):
   - Merchandise subtotal ≥ CNY 200 (d=false)
   - Order placed on weekend (f=false)
   - If true, apply "CNY 20 off"

3. If condition 2 is false, check condition 3 (likely b AND a):
   - Membership status is "Member" (b=true)
   - First order (a=true)
   - If true, apply "Free shipping"

4. If all conditions are false, apply default "No promotion"

## Cautions
- Requires explicit condition definitions not provided in context
- Assumes standard promotion mappings based on retrieved skills
- Membership status (b) and order day (f) may have overriding influence in some scenarios
- Subtotal threshold (d) is critical for some promotions but not met in this case

Current observations and environment feedback always override this skill.