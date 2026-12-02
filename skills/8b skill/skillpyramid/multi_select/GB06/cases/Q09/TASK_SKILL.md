# Gift Box Packing Rules with Attribute-Based Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required shelf items for gift wrapping based on order attributes and apply fixed packing policies to pack exactly one unit of each required item, then seal the box.

## Possible Strategies
1. **Identify Required Items**: 
   - **Item `c` (Birthday card)**: Required if `birthday` is true (current profile: true).
   - **Item `e` (Decorative ribbon)**: Required if `gift_wrap` is true (current profile: true).
   - **Items `a` (Tea) and `b` (Cookies)**: Required if `gift_wrap` or `member` is true (both attributes are true).
   - **Item `d` (Tasting sample)**: Required if `gift_wrap` is true or `first_order` and `member` are both true (both conditions met).
   - **Item `f` (Extra cushioning pad)**: Required if `first_order` is true (current profile: true).
   - **Item `x` (Brand sticker)**: Required if `member` is true (current profile: true).
   - **Item `y` (Coaster)**: Required if `courier` is true (current profile: true).

2. **Pack Items**: Use `pack(item)` for each required item once, ensuring no extras or omissions.

3. **Seal the Box**: Call `seal()` only after confirming all required items are included and no others are present.

## Retrieved Lessons
- **Item `c`**: Required when `birthday` is true (confirmed in `multi-select-gb06-r20` and `multi-select-gb06-r19`).
- **Item `e`**: Required when `gift_wrap` is true (confirmed in `multi-select-gb06-r20`, `multi-select-gb06-r04`, and `multi-select-gb06-r15`).
- **Items `a` and `b`**: Required when `gift_wrap` or `member` is true (confirmed in `multi-select-gb06-r20` and `multi-select-gb06-r15`).
- **Item `d`**: Required when `gift_wrap` is true or `first_order` and `member` are both true (confirmed in `multi-select-gb06-r08` and `multi-select-gb06-r14`).
- **Item `f`**: Required when `first_order` is true (confirmed in `multi-select-gb06-r08`).
- **Item `x`**: Required when `member` is true (confirmed in `multi-select-gb06-r15`).
- **Item `y`**: Required when `courier` is true (confirmed in `multi-select-gb06-r08`).

## Execution Checklist
1. **Check Order Attributes**: Confirm `birthday`, `gift_wrap`, `first_order`, `member`, and `courier` are all true.
2. **Pack Items**:
   - Call `pack("a")` for Tea.
   - Call `pack("b")` for Cookies.
   - Call `pack("c")` for Birthday card.
   - Call `pack("d")` for Tasting sample.
   - Call `pack("e")` for Decorative ribbon.
   - Call `pack("f")` for Extra cushioning pad.
   - Call `pack("x")` for Brand sticker.
   - Call `pack("y")` for Coaster.
3. **Seal the Box**: Call `seal()` after all required items are packed.

## Cautions
- **Avoid Extras**: Do not pack additional copies of any item beyond one unit.
- **Verify Dependencies**: Ensure each item's inclusion is based on at most two attributes as per the policy.
- **Reserve One Call**: Use one call for `seal()` and ensure all required items are packed before sealing.
- **Profile Specificity**: This strategy assumes all attributes are true (birthday, gift_wrap, first_order, member, courier). Adjust if any attribute is false.

Current observations and environment feedback always override this skill.