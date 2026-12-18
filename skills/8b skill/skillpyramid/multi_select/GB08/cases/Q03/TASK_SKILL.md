# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required shelf items for gift wrapping based on order attributes and pack exactly one unit of each required item, then seal the box.

## Possible Strategies
1. Analyze order attributes (birthday, member, first_order, gift_wrap, courier)
2. Select required items based on attribute combinations
3. Pack exactly one unit of each required item
4. Seal the box when all required items are packed

## Retrieved Lessons
- **Item a (Tea)**: Required if `member=true` or `first_order=true` (from multi-select-gb08-r03)
- **Item b (Cookies)**: Required if `first_order=true` (from multi-select-gb08-r03)
- **Item f (Extra cushioning pad)**: Required if `first_order=true` (from multi-select-gb08-r03)
- **Item x (Brand sticker)**: Required if `member=true` (from multi-select-gb08-r03)
- **Item c (Birthday card)**: Required if `birthday=true` (from multi-select-gb08-r10)
- **Item e (Decorative ribbon)**: Not required when `gift_wrap=false` (from multi-select-gb08-r03)
- **Item y (Coaster)**: Not required when `courier=false` (from multi-select-gb08-r20)

## Execution Checklist
1. **Check order attributes**: birthday=true, member=true, first_order=true, gift_wrap=false, courier=false
2. **Pack required items**:
   - Pack `a` (Tea) because `member=true` or `first_order=true`
   - Pack `b` (Cookies) because `first_order=true`
   - Pack `f` (Extra cushioning pad) because `first_order=true`
   - Pack `x` (Brand sticker) because `member=true`
   - Pack `c` (Birthday card) because `birthday=true`
3. **Avoid packing**:
   - Skip `e` (Decorative ribbon) since `gift_wrap=false`
   - Skip `y` (Coaster) since `courier=false`
4. **Seal the box** when the box contains exactly the required items (no extras)

## Cautions
- Ensure no extra items are packed (e.g., `e` or `y` may be unneeded)
- Verify all required items are included (e.g., `c` for `birthday=true`)
- Reserve one call to seal the box after packing all required items
- The policy may require items based on attribute combinations not explicitly stated
- Gift_wrap=false might exclude certain decorative items
- First_order might require a welcome item (e.g., `b` or `f`)
- Birthday requires a birthday card (`c`)

Current observations and environment feedback always override this skill.