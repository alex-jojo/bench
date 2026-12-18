# Gift Box Packing Skill Based on Order Profile

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items for gift packaging based on order attributes (birthday, courier, member) and pack exactly one unit of each required item before sealing the box.

## Possible Strategies
1. Use conditional rules to select items based on order attributes.
2. Pack one unit of each required item.
3. Seal the box only when it contains exactly the required items.

## Retrieved Lessons
- **Conditional Item Inclusion**: 
  - Include item `c` (Birthday card) when `birthday` is true.
  - Include item `f` (Extra cushioning pad) when `courier` is true.
  - Include item `e` (Decorative ribbon) when `gift_wrap` is true (not required here).
- **Member-Driven Rules**:
  - Item `b` (Cookies) is required when `gift_wrap` is false (current profile).
  - Item `a` (Tea) is not required here due to `member` being true and `first_order` being false.
- **Avoid Unnecessary Items**:
  - Do not include `x` (Brand sticker) or `y` (Coaster) unless explicitly required.

## Execution Checklist
- **Check Order Attributes**: Confirm `birthday=true`, `courier=true`, `member=true`, `gift_wrap=false`, `first_order=false`.
- **Pack Required Items**:
  - Pack `b` (Cookies) because `gift_wrap` is false.
  - Pack `c` (Birthday card) because `birthday` is true.
  - Pack `f` (Extra cushioning pad) because `courier` is true.
- **Verify Box Contents**: Ensure the box contains only `b`, `c`, and `f` (no extras, no omissions).
- **Seal the Box**: Call `seal()` only after confirming all required items are present.

## Cautions
- **Avoid Overpacking**: Do not include items like `a` (Tea) or `d` (Tasting sample) unless explicitly required by other rules.
- **No Extra Items**: Ensure the box contains exactly the required items; additional items will reduce the reward.
- **Profile-Specific Rules**: This skill applies only to the current profile (`birthday=true`, `courier=true`, `member=true`). Adjust rules for different profiles.

Current observations and environment feedback always override this skill.