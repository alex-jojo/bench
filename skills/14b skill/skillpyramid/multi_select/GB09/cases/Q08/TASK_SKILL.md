# Pack Required Items for Courier Delivery (Member Profile)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift box items for orders with `courier: true` and `member: true` attributes according to the store's fixed packing policy.

## Possible Strategies
1. Apply courier-specific rules from retrieved skills
2. Evaluate member status for potential item requirements
3. Confirm no additional requirements from other attributes
4. Seal box with only required items

## Retrieved Lessons
- **pack-extra-cushioning-pad-for-courier**: Demonstrates that item `f` (Extra cushioning pad) is required when `courier: true`
- **multi-select-gb09-r07**: Shows handling of courier and member attributes in packing decisions
- **multi-select-gb09-r19**: Provides pattern for evaluating shelf items against order attributes

## Execution Checklist
1. Confirm `courier: true` in order attributes
   - If true, pack item `f` (Extra cushioning pad)
2. Check for member-specific requirements
   - No explicit rules found for member status in current context
3. Verify no other attributes (birthday, first_order, gift_wrap) require additional items
   - Current order has `birthday: false`, `first_order: false`, `gift_wrap: false`
4. Ensure box contains exactly one unit of required item(s)
   - Only item `f` is required based on available evidence
5. Seal box when all required items are packed and no extras are present

## Cautions
- Do not assume item requirements based on name matching attributes
- Verify no additional requirements from member status when no explicit rules exist
- Ensure only one unit of each required item is packed
- Avoid including items with no evidence of requirement (e.g., a, b, c, d, e, x, y)

Current observations and environment feedback always override this skill.