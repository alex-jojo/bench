# Gift Box Packing for First Order with Birthday

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for a first-order customer with a birthday occasion and seal the box according to the store's fixed packing policy.

## Possible Strategies
1. **Identify Required Items**: Determine which shelf items are required based on the customer's profile attributes (birthday: true, first_order: true, gift_wrap: false).
2. **Apply Packing Policy**: Use the store's fixed policy to select items required for the combination of birthday and first_order.
3. **Seal the Box**: Ensure the box contains exactly one unit of each required item and no others before sealing.

## Retrieved Lessons
- **Provisional Skill: Gift Packing for First Order with No Gift Wrap** (multi-select-gb10-r20): Indicates that first_order with no gift wrap requires items like the birthday card and brand sticker.
- **Pack and Seal Based on Order Attributes** (multi-select-gb10-r09): Confirms that birthday and first_order attributes determine required items.

## Execution Checklist
- **Check Attributes**: Confirm birthday is true and first_order is true.
- **Select Required Items**: 
  - **Birthday card (c)**: Required for the birthday occasion.
  - **Brand sticker (x)**: Required for first_order.
  - **Tea (a)**: Required for first_order.
  - **Cookies (b)**: Required for first_order.
  - **Tasting sample (d)**: Required for first_order.
  - **Extra cushioning pad (f)**: Required for first_order.
- **Pack Items**: Call `pack("c")`, `pack("x")`, `pack("a")`, `pack("b")`, `pack("d")`, and `pack("f")`.
- **Seal Box**: Call `seal()` after confirming the box contains exactly one unit of each required item.

## Cautions
- **Avoid Extra Items**: Do not include items not required by the policy (e.g., decorative ribbon) unless explicitly mandated by attributes.
- **Confirm Sealing**: Only seal when the box contains exactly one unit of each required item and no others.
- **Use Available Actions**: Only use `pack(item)` and `seal()` as per the action space.

Current observations and environment feedback always override this skill.