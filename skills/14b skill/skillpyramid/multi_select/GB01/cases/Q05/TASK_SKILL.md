# Conditional Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items for gift box packing based on order attributes and the store's fixed policy, ensuring exactly one unit of each required item is packed before sealing.

## Possible Strategies
Evaluate each shelf item against order attributes using conditional logic. Pack required items exactly once each, then seal the box when all requirements are satisfied.

## Retrieved Lessons
- conditional-item-inclusion: Provides atomic logic for item inclusion based on order attributes (c, e, f for birthday, gift_wrap, courier)
- multi-select-gb01-r18: Demonstrates gift-packing workflow with conditional item inclusion and exclusion of unconfirmed items

## Execution Checklist
1. Check order attributes: birthday, gift_wrap, courier, first_order, member (all false in this case)
2. Apply conditional logic:
   - c (Birthday card) required if birthday is true (false here)
   - e (Decorative ribbon) required if gift_wrap is true (false here)
   - f (Extra cushioning pad) required if courier is true (false here)
   - a (Tea) and b (Cookies) required if first_order and member are both true (first_order is false here)
   - d (Tasting sample) required if gift_wrap is true (false here)
   - x (Brand sticker) explicitly excluded under all conditions
3. No items are required when all attributes are false
4. Seal the box with no items as no requirements are met

## Cautions
- No explicit item-requirement rules are provided in the context
- Must strictly follow the store's fixed policy rather than assumptions
- Requires careful evaluation of each item against up to two attributes
- Avoid adding items not explicitly required by the policy

Current observations and environment feedback always override this skill.