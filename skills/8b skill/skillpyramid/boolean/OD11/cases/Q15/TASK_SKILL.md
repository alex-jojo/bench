# Promotion Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the correct promotion based on sequential condition evaluation using order facts, with fallback to "No promotion" if none apply.

## Possible Strategies
1. Check if the subtotal meets the threshold (d) or if the order was placed via app (c) - triggers "CNY 20 off"
2. If not, check for Saturday (f) and store-brand (e) combination - triggers "CNY 20 off" with feedback handling
3. If neither, check for member (b) and store-brand (e) - triggers "Double points"
4. Default to "No promotion" if all conditions fail

## Retrieved Lessons
- Prioritize "CNY 20 off" for subtotal ≥200 (d) or app (c) as first true condition
- Handle Saturday (f) and store-brand (e) combinations with feedback validation
- Use "Double points" for member (b) and store-brand (e) when applicable
- Default to "No promotion" only when all conditions are false

## Execution Checklist
1. Check if `merchandise_subtotal_cny_before_discounts_excluding_shipping` ≥ 200 (condition d)
   - If true, apply "CNY 20 off"
2. If d is false, check if order was placed on Saturday (f) and includes store-brand (e)
   - If true, apply "CNY 20 off" (with feedback validation)
3. If previous conditions fail, check if customer is a member (b) and order includes store-brand (e)
   - If true, apply "Double points"
4. If all conditions fail, apply "No promotion"

## Cautions
- Conditions must be evaluated in strict order: d → f+e → b+e
- "CNY 20 off" may require feedback validation for Saturday/store-brand combinations
- Ensure subtotal threshold (d) is checked before other conditions
- Default to "No promotion" only when all conditions are explicitly false
- Verify feedback rules override "CNY 20 off" when required

Current observations and environment feedback always override this skill.