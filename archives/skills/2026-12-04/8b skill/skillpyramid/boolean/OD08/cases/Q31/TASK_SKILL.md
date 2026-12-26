# Promotion Selection Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate store promotion based on order attributes by evaluating three ordered conditions and a default.

## Possible Strategies
1. Evaluate conditions in sequence: (a AND e), (b AND f), (c OR d)
2. Apply the first true condition's corresponding promotion
3. Default to "No promotion" if all conditions are false

## Retrieved Lessons
- When a customer's first order (a) and store-brand item (e) are true, "Double points" applies (OD-od08-h20)
- Weekend orders (f) with membership (b) may trigger "Free shipping" (OD-od08-h20)
- App orders (c) or subtotal ≥ CNY 200 (d) trigger "CNY 20 off" (OD-od08-h13)
- Default to "No promotion" if all conditions fail (OD-od08-h16)

## Execution Checklist
1. Check if (a AND e) is true (first order with store-brand item)
   - If true, apply "Double points"
2. If condition 1 fails, check if (b AND f) is true (member on weekend)
   - If true, apply "Free shipping"
3. If condition 2 fails, check if (c OR d) is true (app order or subtotal ≥ CNY 200)
   - If true, apply "CNY 20 off"
4. If all conditions fail, apply "No promotion"

## Cautions
- Conditions must be evaluated in strict order
- Subtotal threshold is CNY 200 (d)
- Store-brand item (e) and weekend (f) may interact with other conditions
- Feedback overrides all pre-existing assumptions

Current observations and environment feedback always override this skill.