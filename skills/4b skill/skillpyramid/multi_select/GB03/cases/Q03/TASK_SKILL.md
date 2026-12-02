# Pack and Seal Gift Box for Birthday, Member, First Order (No Gift Wrap)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of required items for a birthday, first order, member profile with no gift wrap and seal the box.

## Possible Strategies
1. **Identify Required Items**: Based on profile attributes (birthday: true, first_order: true, member: true, gift_wrap: false), determine which shelf items are required.
2. **Pack Items**: Use the `pack(item)` tool to add one unit of each required item.
3. **Seal Box**: Call `seal()` only after confirming the box contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **multi-select-gb03-r20**: When `first_order` and `member` are true, and `gift_wrap` is false, items `a` (Tea), `b` (Cookies), and `d` (Tasting sample) are required.
- **multi-select-gb03-r13**: When `birthday` is true, `member` and `first_order` are true, and `gift_wrap` is false, `c` (Birthday card) is not required (as `gift_wrap` is false, and `c` is only required when `gift_wrap` is true).

## Execution Checklist
1. **Check Profile Attributes**: Confirm `birthday: true`, `first_order: true`, `member: true`, `gift_wrap: false`.
2. **Pack Required Items**:
   - Call `pack("a")` to add Tea.
   - Call `pack("b")` to add Cookies.
   - Call `pack("d")` to add Tasting sample.
3. **Seal Box**:
   - After packing `a`, `b`, and `d`, call `seal()` to finalize the box.
   - Ensure the box contains exactly one unit of each required item and no others.

## Cautions
- **Avoid Extra Items**: Do not pack items like `c` (Birthday card), `e` (Decorative ribbon), `x` (Brand sticker), or `y` (Coaster) unless explicitly required by the profile.
- **Confirm Attributes**: Ensure the current profile matches the conditions (birthday: true, first_order: true, member: true, gift_wrap: false) before proceeding.
- **Sealing Timing**: Reserve the final call to `seal()` only after all required items are packed once and no extras are added.

Current observations and environment feedback always override this skill.