# Promotion Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the correct promotion based on sequential condition evaluation using order characteristics.

## Possible Strategies
1. Evaluate conditions in sequence: 
   - First condition: (a OR c OR e) - First order, app placement, or store-brand item
   - Second condition: (d OR f) - Subtotal ≥200 or weekend placement
   - Third condition: b - Membership status
2. Apply "Double points" for first orders (a)
3. Apply "CNY 20 off" for app (c) or subtotal ≥200 (d)
4. Apply "Free shipping" for store-brand (e) on weekends (f)
5. Default to "No promotion" if all conditions fail

## Retrieved Lessons
- Use sequential condition evaluation with priority to first true condition
- Store-brand items (e) on weekends (f) trigger special handling
- App placement (c) and subtotal threshold (d) are key condition triggers
- Regular customers (b false) require distinct evaluation logic

## Execution Checklist
1. Check if order meets first condition (a, c, or e):
   - If true, apply "Double points" for first orders (a)
   - If false, proceed to second condition
2. Check second condition (d or f):
   - If true, apply "CNY 20 off" for app (c) or subtotal ≥200 (d)
   - If false, proceed to third condition
3. Check third condition (b):
   - If true, apply "Free shipping" for members (b)
   - If false, default to "No promotion"
4. Confirm promotion selection excludes invalid options and follows evaluation order

## Cautions
- Conditions must be evaluated in exact order
- Default applies only when all three conditions are false
- Saturday placement (f) interacts with store-brand (e) for special promotions
- Feedback handling must preserve original condition evaluation order
- Avoid assuming direct fact→promotion mappings without verification

Current observations and environment feedback always override this skill.