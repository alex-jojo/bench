# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items to pack for a gift box based on order attributes and seal the box when all required items are included exactly once.

## Possible Strategies
1. **Verify gift_wrap status**: Confirm `gift_wrap` is true (current profile indicates it is)
2. **Identify base gift wrapping items**: Use `a` (Tea), `b` (Cookies), and `e` (Decorative ribbon) as required when `gift_wrap` is true
3. **Check additional conditions**: 
   - Birthday cards (`c`) are only required if `birthday` is true (current profile shows it is false)
   - First-order items (`a`, `b`) are only required if `first_order` is true (current profile shows it is false)
4. **Ensure exact quantities**: Pack exactly one unit of each required item
5. **Seal the box**: Confirm no extras or omissions before sealing

## Retrieved Lessons
- **Core gift wrapping items** (`a`, `b`, `e`) are always required when `gift_wrap` is true
- **Birthday cards** (`c`) are conditionally required when `birthday` is true
- **First-order items** (`a`, `b`) are conditionally required when `first_order` is true
- **No additional items** (`d`, `f`, `x`, `y`) are required under current conditions

## Execution Checklist
- **Confirm `gift_wrap` is true** (current profile indicates it is)
- **Pack `a` (Tea)** - Required for gift wrapping
- **Pack `b` (Cookies)** - Required for gift wrapping
- **Pack `e` (Decorative ribbon)** - Required for gift wrapping
- **Verify no other items** (`c`, `d`, `f`, `x`, `y`) are included
- **Call seal()** when box contains exactly `a`, `b`, and `e`

## Cautions
- Do not include `c` (Birthday card) as `birthday` is false
- Do not include `d`, `f`, `x`, or `y` as no conditions require them
- Reserve one call to seal the box
- Ensure no items are packed more than once
- Current observations override all policy assumptions

Current observations and environment feedback always override this skill.