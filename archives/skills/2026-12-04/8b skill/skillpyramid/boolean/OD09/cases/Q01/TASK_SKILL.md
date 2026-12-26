# Promotion Selection Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on sequential condition checks using shared evaluation logic for specific order characteristics.

## Possible Strategies
1. Check if the customer is a member (b) and the subtotal meets the threshold (d) for "Double points"
2. If not, check if the order was placed via app (c) or subtotal meets threshold (d) for "CNY 20 off"
3. If not, check if the order contains a store-brand item (e) or placed on weekend (f) for "CNY 20 off"
4. Default to "No promotion" if all conditions fail

## Retrieved Lessons
- When both membership (b) and subtotal ≥200 (d) are true, apply "Double points" (od-od09-h11)
- When app (c) or subtotal ≥200 (d) is true, apply "CNY 20 off" (od-od09-h08)
- When store-brand item (e) or weekend (f) is true, apply "CNY 20 off" (od-od09-h13)
- Use sequential condition evaluation with exact order (od-od09-h01)

## Execution Checklist
1. Check if membership (b) and subtotal ≥200 (d) are both true
   - If yes, select "Double points"
2. Else, check if app (c) or subtotal ≥200 (d) is true
   - If yes, select "CNY 20 off"
3. Else, check if store-brand item (e) or weekend (f) is true
   - If yes, select "CNY 20 off"
4. Else, select "No promotion"

## Cautions
- Ensure conditions are evaluated in exact order
- Verify subtotal meets threshold (≥200 CNY)
- Confirm weekend (Saturday/Sunday) status
- Avoid assuming condition mappings not explicitly defined
- Prioritize "Double points" over "CNY 20 off" when both conditions apply

Current observations and environment feedback always override this skill.