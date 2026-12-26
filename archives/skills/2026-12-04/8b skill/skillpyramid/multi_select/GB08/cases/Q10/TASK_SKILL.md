# Conditional Gift Box Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required shelf items based on order attributes (birthday, courier, member) and execute packing operations for gift box preparation.

## Possible Strategies
1. Evaluate order attributes to identify required items
2. Pack exactly one unit of each required item
3. Seal the box after confirming all required items are included

## Retrieved Lessons
- **Item a (Tea)**: Required when `member` is true (from multi-select-gb08-r04 and multi-select-gb08-r20)
- **Item b (Cookies)**: Required when `first_order` is false (from multi-select-gb08-r04)
- **Item c (Birthday card)**: Required only if `birthday` is true (from multi-select-gb08-r04)
- **Item d (Tasting sample)**: Required when `courier` is true (from multi-select-gb08-r04)
- **Item f (Extra cushioning pad)**: Required when `courier` is true (from multi-select-gb08-r04)

## Execution Checklist
1. **Check order attributes**: 
   - `birthday`: true → include item c
   - `courier`: true → include items d and f
   - `member`: true → include item a
   - `first_order`: false → include item b
   - `gift_wrap`: false → exclude item e
2. **Pack required items**:
   - Call `pack(a)` for Tea
   - Call `pack(b)` for Cookies
   - Call `pack(c)` for Birthday card
   - Call `pack(d)` for Tasting sample
   - Call `pack(f)` for Extra cushioning pad
3. **Seal the box**:
   - Call `seal()` after confirming all required items are included

## Cautions
- Ensure exactly one unit per required item
- Avoid packing items not specified in the policy
- Verify all required items are included before sealing
- Do not include items like e (Decorative ribbon) or x/y (Brand sticker/Coaster) unless explicitly required by attributes
- Reserve one call to finish with `seal()`

Current observations and environment feedback always override this skill.