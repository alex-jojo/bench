# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required gift box items based on order attributes, pack exactly one unit of each required item, and seal the box.

## Possible Strategies
1. Identify required items using attribute-based rules
2. Pack one unit of each required item
3. Seal the box with no extra items

## Retrieved Lessons
- **Birthday card (c)** is required when `birthday` is true (confirmed by R13)
- **Decorative ribbon (e)** is required for `gift_wrap` true (R12)
- **Extra cushioning pad (f)** is required for `courier` true (R12)
- **Tea (a), Cookies (b), Tasting sample (d)** are required for `first_order` true and `gift_wrap` true (R12)
- **Brand sticker (x) and Coaster (y)** are not required in this profile (R04, R13)

## Execution Checklist
1. **Check order attributes**: birthday=true, courier=true, first_order=true, gift_wrap=true, member=true
2. **Pack required items**:
   - Pack **a** (Tea) for `first_order` and `gift_wrap`
   - Pack **b** (Cookies) for `first_order` and `gift_wrap`
   - Pack **c** (Birthday card) for `birthday` true
   - Pack **d** (Tasting sample) for `first_order` true
   - Pack **e** (Decorative ribbon) for `gift_wrap` true
   - Pack **f** (Extra cushioning pad) for `courier` true
3. **Seal the box** after confirming exactly these items (no extras)

## Cautions
- Avoid packing **x** (Brand sticker) or **y** (Coaster) as they are not required in this profile
- Verify all required items are included before sealing
- Reserve one call for sealing (total 6 pack + 1 seal = 7 calls)

Current observations and environment feedback always override this skill.