# Gift Packing for Birthday, Courier, and Member

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for a birthday order with courier delivery and member status, ensuring the box contains only required items and is sealed correctly.

## Possible Strategies
1. **Evaluate Attributes**: Check the order's attributes (birthday: true, courier: true, member: true) to determine required items.
2. **Identify Required Items**: Based on the policy, required items include the birthday card (c), extra cushioning pad (f), and possibly the coaster (y) for courier delivery.
3. **Pack Required Items**: Use `pack(item)` to add one unit of each required item.
4. **Seal the Box**: Call `seal()` only after confirming the box contains exactly one unit of each required item and no extras.

## Retrieved Lessons
- **Birthday Card (c)**: Always required when `birthday` is true.
- **Extra Cushioning Pad (f)**: Required when `courier` is true.
- **Coaster (y)**: May be required for courier delivery, but evidence from historical attempts suggests it is not required in this profile.

## Execution Checklist
- **Check Attributes**: Confirm `birthday: true`, `courier: true`, and `member: true`.
- **Pack Items**: 
  - `pack("c")` for the birthday card.
  - `pack("f")` for the extra cushioning pad.
- **Seal Box**: 
  - Call `seal()` only after confirming the box contains exactly one unit of "c" and "f" with no other items.

## Cautions
- **Avoid Extra Items**: Do not pack items like "a" (Tea), "b" (Cookies), "d" (Tasting sample), "e" (Decorative ribbon), "x" (Brand sticker), or "y" (Coaster) unless explicitly required by the policy.
- **Verify Sealing**: Ensure the box contains exactly one unit of each required item before sealing. Extra items or missing items will result in a failed task.
- **Environment Feedback**: Current observations and environment feedback always override this skill.