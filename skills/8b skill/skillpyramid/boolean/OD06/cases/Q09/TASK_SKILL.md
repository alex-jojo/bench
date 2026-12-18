# Promotion Selection Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on order conditions and their evaluation order.

## Possible Strategies
1. Identify true conditions from order data
2. Evaluate conditions in specified order
3. Select promotion based on first true condition

## Retrieved Lessons
- Store-brand items (e) often qualify for "Free shipping" (OD-od06-h14)
- First-time orders (a) with membership (b) trigger "Double points" (OD-od06-h11)
- Membership (b) and subtotal (d) combinations influence "Double points" or "Free shipping" (OD-od06-h02)
- Weekend orders (f) may influence promotion selection (OD-od06-h15)

## Execution Checklist
- **Check true conditions**: 
  - a (prior orders 0) = true
  - b (member) = false
  - c (app) = true
  - d (subtotal ≥200) = false
  - e (store-brand) = true
  - f (Saturday) = true
- **Evaluate conditions in order**:
  - If first condition checks (a AND b) → "Double points" (but b is false)
  - If second condition checks (c AND d) → "CNY 20 off" (but d is false)
  - If third condition checks (e OR f) → "Free shipping" (both e and f are true)
- **Select promotion**: "Free shipping" is the first true condition

## Cautions
- Condition evaluation order is critical; default ("No promotion") applies only if all conditions are false
- Store-brand items (e) often map to "Free shipping" but alternative mappings are possible
- Weekend orders (f) may influence promotion selection if evaluated before other conditions

Current observations and environment feedback always override this skill.