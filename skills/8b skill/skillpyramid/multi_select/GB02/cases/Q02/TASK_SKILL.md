# Gift Box Packing Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items to pack based on order attributes like birthday and first_order, then seal the box with exactly those items.

## Possible Strategies
1. Check order attributes to identify required items
2. Pack one unit of each required item
3. Seal the box when it contains exactly the required items

## Retrieved Lessons
- **Conditional Item Inclusion**: 
  - Pack `c` (Birthday card) if `birthday` is true
  - Pack `a` (Tea) and `b` (Cookies) if `first_order` is true
  - Do not pack `e` (Decorative ribbon) when `gift_wrap` is false
  - Exclude `d`, `f`, `x`, and `y` unless explicitly required by conditions

## Execution Checklist
1. **Check birthday**: True → Include `c` (Birthday card)
2. **Check first_order**: True → Include `a` (Tea) and `b` (Cookies)
3. **Verify gift_wrap**: False → Exclude `e` (Decorative ribbon)
4. **Confirm no extras**: Ensure only `a`, `b`, and `c` are in the box
5. **Seal** when box contains exactly `a`, `b`, and `c`

## Cautions
- Assumes fixed policy; may need adjustment for different attribute combinations
- Does not include items like `d` (Tasting sample) or `f` (Extra cushioning pad) unless conditions change
- Ensure no unneeded items are packed (e.g., `x`, `y`)

Current observations and environment feedback always override this skill.