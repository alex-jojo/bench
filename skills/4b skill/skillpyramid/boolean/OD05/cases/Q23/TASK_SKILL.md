# Promotion Chooser

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on order conditions.

## Possible Strategies
1. Check if (member + app order) → "Double points"
2. Check if (weekend order) → "Free shipping"
3. Check if (store-brand item + subtotal ≥ 200) → "CNY 20 off"
4. Default to "No promotion"

## Retrieved Lessons
- "Double points" for member + app orders (OD-od05-h17)
- "Free shipping" for weekend orders (OD-od05-h08)
- "CNY 20 off" for store-brand items with subtotal ≥ 200 (OD-od05-h14)

## Execution Checklist
- Check if membership is "Member" (b) and order via app (c)
  - In this case: b = true, c = false (order via Website) → condition fails
- Check if order day is Saturday/Sunday (f)
  - In this case: f = true (Saturday) → condition passes
- Check if subtotal ≥ 200 (d) and includes store-brand item (e)
  - In this case: d = false (86 < 200), e = true → condition fails

## Cautions
- Conditions must be evaluated in strict order of priority
- Weekend promotions override other conditions when applicable
- Current observations override this skill