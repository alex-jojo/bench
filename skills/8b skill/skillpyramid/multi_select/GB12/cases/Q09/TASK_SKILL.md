# Gift Box Attribute Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required shelf items for gift packaging based on order attributes and pack exactly one unit of each required item before sealing.

## Possible Strategies
1. Analyze order attributes (birthday, member, first_order, gift_wrap, courier)
2. Apply packing rules to determine required items:
   - Always include: 
     - f (Extra cushioning pad) if courier is true
     - x (Brand sticker) if member or first_order is true
     - y (Coaster) if member or first_order is true
   - Conditional inclusions:
     - a (Tea) if member or first_order is true
     - b (Cookies) if first_order is true or member is true
     - c (Birthday card) if birthday is true
     - d (Tasting sample) if gift_wrap or first_order is true
     - e (Decorative ribbon) if gift_wrap or first_order is true
3. Pack exactly one unit of each required item
4. Seal the box when all required items are included and no extras exist

## Retrieved Lessons
- Always include f when courier is true (confirmed in R03, R08, R10, R14, R18, R19)
- x and y require member or first_order status (R04, R07, R09)
- a and b are included when member or first_order is true (R04)
- c requires birthday status (R04, R16)
- d and e need gift_wrap or first_order (R03, R04)
- Avoid including e when gift_wrap is false (R03, R04)

## Execution Checklist
- Verify courier status (true) → pack f
- Check member/first_order status (both true) → pack x, y
- Confirm birthday status (true) → pack c
- Validate gift_wrap/first_order (both true) → pack d, e
- Ensure member/first_order → pack a, b
- Confirm no extra items in the box
- Reserve one call to seal the box

## Cautions
- Attribute combinations may require multiple items
- Avoid overpacking by strictly following rules
- Verify item requirements independently for each attribute
- Do not include items when conditions are not met (e.g., e when gift_wrap is false)
- Confirm all required items are included before sealing

Current observations and environment feedback always override this skill.