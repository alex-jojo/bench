# Gift Box Packing Conditional Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items for gift packing based on order attributes and shelf inventory when no active flags are present, then pack and seal the box.

## Possible Strategies
1. Analyze order attributes (birthday, gift_wrap, etc.) to determine required items.
2. Cross-reference with shelf inventory to identify applicable items.
3. Pack one unit of each required item.
4. Seal the box when it contains exactly the required items.

## Retrieved Lessons
- **conditional-item-inclusion-based-on-order-attributes**: Items are included based on active attributes (e.g., `member`, `first_order`, `birthday`, `gift_wrap`). When all attributes are false, no items are required.
- **multi-select-gb12-r05**: When `gift_wrap` is false, exclude `c` (Birthday card) and `e` (Decorative ribbon). When `first_order` is false, exclude `d` (Tasting sample).
- **multi-select-gb12-r08**: Items like `f` (Extra cushioning pad) are only required if `courier` is true, which is not the case here.

## Execution Checklist
- **Check order attributes**: Confirm `birthday`, `member`, `first_order`, `gift_wrap`, and `courier` are all false.
- **Identify required items**: Based on inactive attributes, no items are required (per policy).
- **Pack items**: No items need to be packed since none are required.
- **Seal the box**: Call `seal()` when the box is empty and contains exactly the required items (none in this case).

## Cautions
- Assumes all attributes are inactive when no flags are present. If hidden flags exist, adjust based on updated attributes.
- No items are required when all attributes are false, so sealing an empty box is valid.
- Avoid packing any items if they are not explicitly required by active attributes.

Current observations and environment feedback always override this skill.