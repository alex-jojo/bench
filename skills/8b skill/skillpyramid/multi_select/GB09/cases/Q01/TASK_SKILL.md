# Gift Box Packing Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items are required based on order attributes, pack exactly one unit of each required item, and seal the box correctly.

## Possible Strategies
1. Evaluate order attributes (birthday, member, first_order, gift_wrap, courier)
2. Apply attribute-based rules to determine required items
3. Pack exactly one unit of each required item
4. Seal the box when all required items are packed

## Retrieved Lessons
- **pack-f-if-courier**: Pack item `f` (Extra cushioning pad) only when `courier` is true
- **multi-select-gb09-r11**: Items are required based on attribute combinations (e.g., `first_order`, `member`, `gift_wrap`)
- **multi-select-gb09-r02**: Profile-specific rules for courier handling and first_order
- **multi-select-gb09-r16**: Items like `e` (Decorative ribbon) may be required under specific conditions

## Execution Checklist
1. **Check order attributes**: All attributes (birthday, member, first_order, gift_wrap, courier) are false in the current profile
2. **Determine required items**:
   - No attributes are true, so items required by attribute conditions are not needed
   - Items marked as "never required" (e.g., `x` Brand sticker) should not be packed
   - No items are explicitly required when all attributes are false
3. **Pack items**: No items need to be packed since no attributes are true and no items are always required
4. **Seal the box**: Call `seal()` when the box contains exactly the required items (none in this case)

## Cautions
- Current profile has no active flags, so attribute-dependent rules may not apply
- Ensure no items are packed that are not explicitly required by the policy
- Sealing requires the box to contain exactly the required items (none in this case)
- Avoid packing items that are marked as "never required" (e.g., `x` Brand sticker)

Current observations and environment feedback always override this skill.