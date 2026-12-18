# Gift Box Conditional Packing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply conditional item inclusion rules based on order attributes to pack exactly one unit of each required shelf item and seal the box.

## Possible Strategies
1. Evaluate order attributes (birthday, gift_wrap, first_order, member, courier)
2. Use conditional rules from `conditional-item-inclusion` to determine required items
3. Pack exactly one unit of each required item using `pack(item)`
4. Seal the box when it contains exactly the required items and no extras

## Retrieved Lessons
- **conditional-item-inclusion**: 
  - If `gift_wrap` is true, pack `e` (Decorative ribbon)
  - If `birthday` is true, pack `c` (Birthday card)
  - If `first_order` or `member` is true, pack `a` (Tea) and `b` (Cookies)
  - Avoid packing items not explicitly required by these conditions
- **multi-select-gb02-r15**: 
  - When `gift_wrap` is false, exclude items like `x`, `y`, `c`, `d`
  - Confirm only items required by active attributes are included
- **multi-select-gb02-r05**: 
  - If `courier` is true, pack `f` (Extra cushioning pad) as a courier-specific rule

## Execution Checklist
1. **Check order attributes**: 
   - `birthday`: false
   - `gift_wrap`: false
   - `first_order`: false
   - `member`: false
   - `courier`: false
2. **Determine required items**: 
   - No attributes are true, so no conditional items are required
   - No default items are specified in the policy
3. **Pack items**: 
   - No items need to be packed (all conditions are false)
4. **Seal the box**: 
   - Call `seal()` when the box is empty and contains exactly zero required items
   - Reserve one call for sealing (12 calls available)

## Cautions
- No active flags imply no conditional requirements
- Avoid packing items not explicitly required by the policy
- Ensure the box is empty before sealing
- Do not assume default items when no attributes are true
- Verify that no unneeded items (e.g., `x`, `y`, `c`, `d`, `f`) are included

Current observations and environment feedback always override this skill.