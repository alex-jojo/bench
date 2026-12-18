# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items are required for a gift box based on order attributes and pack exactly one unit of each required item before sealing.

## Possible Strategies
1. Analyze order attributes to identify required items
2. Pack one unit of each required item using `pack(item)` 
3. Verify box contains exactly required items before sealing

## Retrieved Lessons
- **Item a (Tea)** is always required (from multi-select-gb08-r10)
- **Item e (Decorative ribbon)** is required when `gift_wrap=true` (from multi-select-gb08-r10)
- **Item x (Brand sticker)** is required when `member=true` (from multi-select-gb08-r10)
- **Items b, c, d, f, y** are not required under current attributes (from multi-select-gb08-r19, multi-select-gb08-r20)

## Execution Checklist
1. **Check order attributes**: `gift_wrap=true`, `member=true`, `birthday=false`, `first_order=false`, `courier=false`
2. **Pack required items**:
   - `a` (Tea) - always required
   - `e` (Decorative ribbon) - required for `gift_wrap=true`
   - `x` (Brand sticker) - required for `member=true`
3. **Verify** the box contains exactly these three items
4. **Seal** the box when confirmed

## Cautions
- Do not include items not explicitly required by the current attributes
- Ensure exactly one unit of each required item is packed
- Avoid packing extra items that may cause task failure
- Reserve one call to seal the box after verification

Current observations and environment feedback always override this skill.