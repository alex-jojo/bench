# Promotion Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on order facts and condition evaluation order.

## Possible Strategies
1. Evaluate conditions in order using the order facts
2. Check if the first true condition triggers a promotion
3. If all conditions fail, use the default "No promotion"

## Retrieved Lessons
- The order meets conditions d (subtotal ≥ CNY 200) and e (store-brand item)
- "Double points" was incorrect, narrowing options to "CNY 20 off", "Free shipping", or "No promotion"
- Subtotal thresholds (d) are a common basis for discounts
- Store-brand items (e) and weekend orders (f) may trigger different promotions

## Execution Checklist
1. Verify order facts: 
   - a = true (first order)
   - b = true (member)
   - c = false (website, not app)
   - d = true (218 CNY subtotal)
   - e = true (store-brand item)
   - f = true (Saturday)
2. Evaluate conditions in order:
   - Check if any condition using d (subtotal ≥200) is true
   - If d is evaluated before e or f, select "CNY 20 off"
   - If e or f is evaluated first, consider "Free shipping"
3. Since all conditions are not met, default to "No promotion" if needed

## Cautions
- Conditions may prioritize different facts; ensure correct evaluation order
- Feedback rules out "Double points" but doesn't confirm other options
- The exact condition mapping to promotions is not explicitly defined

Current observations and environment feedback always override this skill.