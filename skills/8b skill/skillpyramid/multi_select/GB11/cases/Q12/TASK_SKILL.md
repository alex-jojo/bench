# Gift Box Conditional Packing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items to pack based on order attributes (birthday, gift_wrap, first_order, courier) using conditional inclusion rules. Ensure exactly one unit of each required item is packed before sealing.

## Possible Strategies
1. **Evaluate item requirements** based on order attributes:
   - Birthday card (`c`) required if `birthday == true`
   - Tea (`a`) and Cookies (`b`) required if `first_order == true`
   - Decorative ribbon (`e`) required if `gift_wrap == true`
   - Tasting sample (`d`) and Extra cushioning pad (`f`) required if `courier == true`
2. **Pack exactly one unit** of each required item using `pack(item)` calls
3. **Seal the box** with `seal()` after confirming all required items are included

## Retrieved Lessons
- **multi-select-gb11-r04**: Birthday card (`c`) is required when `birthday == true`
- **multi-select-gb11-r12**: Tea (`a`), Cookies (`b`), Tasting sample (`d`), and Extra cushioning pad (`f`) are required for `first_order == true` and `courier == true`
- **multi-select-gb11-r10**: Decorative ribbon (`e`) is required when `gift_wrap == true`
- **multi-select-gb11-r15**: Birthday card (`c`) and Decorative ribbon (`e`) are required when `birthday == true` and `gift_wrap == true`

## Execution Checklist
1. **Check order attributes**: Confirm `birthday`, `first_order`, `gift_wrap`, and `courier` are all `true`
2. **Pack required items**:
   - Call `pack('c')` for Birthday card (birthday == true)
   - Call `pack('a')` and `pack('b')` for Tea and Cookies (first_order == true)
   - Call `pack('e')` for Decorative ribbon (gift_wrap == true)
   - Call `pack('d')` and `pack('f')` for Tasting sample and Extra cushioning pad (courier == true)
3. **Verify** the box contains exactly: `['c', 'a', 'b', 'e', 'd', 'f']`
4. **Call seal()** when the box contains exactly the required items and no extras

## Cautions
- **Avoid packing extras**: Ensure no additional items (like `x` or `y`) are included
- **Confirm attribute interactions**: Some items may depend on combinations like `birthday + gift_wrap`
- **Reserve one call for sealing**: Ensure 7 calls total (6 packs + 1 seal) within the 12 call limit
- **Validate quantities**: Each required item must appear exactly once in the final box

Current observations and environment feedback always override this skill.