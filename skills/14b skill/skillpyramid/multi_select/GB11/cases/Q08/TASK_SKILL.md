# Gift Box Packing for First-Order Courier with Gift Wrap

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box for non-birthday orders with first_order=true, courier=true, and gift_wrap=true, following the store's fixed packing policy.

## Possible Strategies
1. Use the standard non-birthday schema (a, b, d) triggered by first_order or courier
2. Add courier-specific padding (f) based on multi-select-gb11-r01
3. Include gift_wrap-related ribbon (e) based on multi-select-gb11-r19 and r08
4. Exclude birthday-specific items (c) and unconfirmed items (x, y)

## Retrieved Lessons
- Standard non-birthday schema requires a (Tea), b (Cookies), and d (Tasting sample) when first_order or courier is true
- Courier delivery (courier=true) requires f (Extra cushioning pad) as per multi-select-gb11-r01
- Gift wrapping (gift_wrap=true) likely requires e (Decorative ribbon) based on multi-select-gb11-r19 and r08
- Birthday card (c) is excluded for non-birthday orders (birthday=false)
- Unconfirmed items (x, y) should be excluded due to no evidence of requirement

## Execution Checklist
1. Confirm order attributes: first_order=true, courier=true, gift_wrap=true, birthday=false
2. Pack a (Tea), b (Cookies), and d (Tasting sample) based on standard non-birthday schema
3. Add f (Extra cushioning pad) for courier delivery
4. Include e (Decorative ribbon) for gift wrapping
5. Verify no unneeded items (c, x, y) are present
6. Seal only when exactly one unit of each required item (a, b, d, f, e) is packed

## Cautions
- Verify item requirements against the fixed policy rather than assuming based on skill names
- Ensure no extra items are packed despite gift_wrap being true
- Birthday is false so birthday-specific items (c) must be excluded
- Only include e (Decorative ribbon) if explicitly required by the policy for gift_wrap
- Courier-specific padding (f) is required but not explicitly mentioned in all skills

Current observations and environment feedback always override this skill.