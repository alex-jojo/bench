# Gift Packing for Birthday, First Order, Courier Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box for a birthday, first order, courier delivery, and gift wrap scenario by identifying required items based on profile attributes.

## Possible Strategies
1. **Identify Required Items**: Based on profile attributes (birthday, first_order, courier, gift_wrap, member), determine which shelf items are required.
2. **Pack Items**: Use the `pack(item)` tool to add exactly one unit of each required item.
3. **Seal Box**: Use the `seal()` tool when the box contains exactly one unit of each required item.

## Retrieved Lessons
- **Birthday and First Order**: Include a birthday card (c) and cushioning pad (f) for protection.
- **Gift Wrap and Courier**: Include a decorative ribbon (e) for wrapping and a brand sticker (x) for courier delivery.
- **Member Status**: Include a brand sticker (x) as a member benefit.

## Execution Checklist
- **Check Attributes**: Confirm birthday, first_order, courier, gift_wrap, and member are all true.
- **Pack Items**: 
  - `pack("c")` for birthday card
  - `pack("e")` for decorative ribbon
  - `pack("f")` for cushioning pad
  - `pack("x")` for brand sticker
  - `pack("a")` for Tea (required when courier and first_order are true)
  - `pack("b")` for Cookies (required when first_order is true and gift_wrap is true)
  - `pack("d")` for Tasting sample (required when courier is true)
- **Seal Box**: Call `seal()` after all required items are packed once.

## Cautions
- Only pack items explicitly required by the profile attributes.
- Ensure the box contains exactly one unit of each required item before sealing.
- Do not add extra items or omit required items based on environmental feedback.
- Current observations and environment feedback always override this skill.