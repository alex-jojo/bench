# Gift Box Packing When Gift Wrap is Enabled

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required shelf items when `gift_wrap` is true, pack exactly one unit of each, and seal the box according to store policy.

## Possible Strategies
1. **Identify Required Items**: 
   - Pack `e` (Decorative ribbon) when `gift_wrap` is true (confirmed by multiple trajectories).
   - Avoid other items unless explicitly required by attribute combinations (none apply here).
2. **Pack Items**: 
   - Use `pack(e)` to add one unit of the required item.
3. **Seal the Box**: 
   - Call `seal()` after confirming the box contains only required items.

## Retrieved Lessons
- **Item e (Decorative ribbon)**: Required when `gift_wrap` is true (confirmed in R04, R11, R18).
- **No Other Requirements**: Other items depend on attributes not active (`birthday`, `member`, `first_order`, `courier` are false).
- **Fixed Policy**: Only one unit of each required item is allowed; no extras or omissions.

## Execution Checklist
- **Check `gift_wrap` Status**: Confirm `gift_wrap` is true.
- **Pack `e`**: Execute `pack(e)` to add the required item.
- **Verify Box Contents**: Ensure no other items are present.
- **Seal the Box**: Call `seal()` with one call remaining.

## Cautions
- **Attribute Limitations**: This skill assumes `gift_wrap` is the sole active attribute. Other attributes may require different rules.
- **No Extraneous Items**: Adding any other item (e.g., `a`, `b`, `c`, etc.) will invalidate task success.
- **Sealing Timing**: Sealing must occur only after confirming the box contains exactly the required item (`e`).

Current observations and environment feedback always override this skill.