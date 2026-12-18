# Gift Box Packing for Birthday and First-Order Customer

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items for a gift box based on birthday and first_order attributes, pack exactly one unit of each, and seal the box.

## Possible Strategies
1. **Identify Required Items**: 
   - **c (Birthday card)**: Required if `birthday` is true (confirmed by multiple trajectories).
   - **d (Tasting sample)**: Required if `first_order` is true (explicitly stated in policy).
   - **a (Tea) and b (Cookies)**: Not required under this profile (evidence from failed attempts suggests they are unneeded).
   - **e (Decorative ribbon) and f (Extra cushioning pad)**: Not required as `gift_wrap` is false.
   - **x (Brand sticker) and y (Coaster)**: Not required in this profile.

2. **Packing Procedure**:
   - Use `pack(item)` for each required item (c and d).
   - Reserve one call to seal the box after confirming exactly the required items are included.

3. **Sealing**:
   - Call `seal()` only when the box contains **exactly** one unit of each required item and no others.

## Retrieved Lessons
- **Birthday Card (c)**: Mandatory for `birthday` = true (confirmed by R04, R13).
- **Tasting Sample (d)**: Mandatory for `first_order` = true (confirmed by R20).
- **Tea (a) and Cookies (b)**: Not required under this profile (evidence from R04 and R20).
- **Gift Wrap (e/f)**: Not required as `gift_wrap` = false.
- **Brand Sticker (x) and Coaster (y)**: No evidence of inclusion in this profile.

## Execution Checklist
- **Check Attributes**: Confirm `birthday` = true and `first_order` = true.
- **Pack Items**: 
  - Call `pack("c")` for the Birthday card.
  - Call `pack("d")` for the Tasting sample.
- **Seal Box**: After packing, call `seal()` to finalize.

## Cautions
- **Avoid Extras**: Do not include unrequired items (e.g., a, b, x, y) to prevent task failure.
- **Attribute Conflicts**: Ensure no other attributes (e.g., `member`, `courier`) override the current policy.
- **Seal Only Once**: Reserve one call for sealing; do not seal prematurely.

Current observations and environment feedback always override this skill.