# Gift Box Packing with Conditional Item Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for an order with gift wrapping (gift_wrap=true) and courier delivery (courier=true) attributes.

## Possible Strategies
1. Check order attributes: gift_wrap=true, courier=true, birthday=false
2. Include decorative ribbon (e) for gift wrapping
3. Include extra cushioning pad (f) for courier delivery
4. Exclude birthday card (c) since birthday=false
5. Pack required items then seal

## Retrieved Lessons
- Conditional-item-inclusion: Add items based on birthday, gift_wrap, and courier attributes
- Multi-select-gb01-r11: Gift wrapping with courier requires specific packaging items
- Multi-select-gb01-r05: Confirm item f (extra cushioning pad) is required for courier delivery

## Execution Checklist
- Verify gift_wrap and courier attributes are true
- Pack item e (Decorative ribbon) for gift wrapping
- Pack item f (Extra cushioning pad) for courier delivery
- Confirm box contains only required items (e and f)
- Call seal() with exactly one unit of each required item

## Cautions
- Do not include items not specified in reference material (a, b, c, d, x, y)
- Ensure no extra copies or missing items
- Verify attribute conditions before packing
- Reserve one call for sealing (total calls: 3 used for packing, 1 for sealing)

Current observations and environment feedback always override this skill.