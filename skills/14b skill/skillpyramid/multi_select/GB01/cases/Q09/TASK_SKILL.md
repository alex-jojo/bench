# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional item selection for gift boxes based on order attributes (birthday, member, first_order, gift_wrap, courier)

## Possible Strategies
1. Use core packing rules for birthday, gift-wrap, and courier attributes
2. Apply profile-specific rules for first-order and member status
3. Combine required items from all applicable rules
4. Seal only when exactly one unit of each required item is present

## Retrieved Lessons
- Core packing rules automatically include:
  - Birthday card (c) when birthday=true
  - Decorative ribbon (e) when gift_wrap=true
  - Extra cushioning (f) when courier=true
- Profile-specific rules for first-order courier deliveries require:
  - Tea (a) and Cookies (b) when first_order=true and courier=true
- Member status triggers:
  - Tea (a) and Cookies (b) when member=true

## Execution Checklist
1. Confirm order attributes: birthday=true, member=true, first_order=true, gift_wrap=true, courier=true
2. Pack items based on attribute rules:
   - [core-packing-rules] → c (birthday), e (gift_wrap), f (courier)
   - [multi-select-gb01-r20] → a (Tea), b (Cookies) (first_order + courier)
   - [multi-select-gb01-r03] → a (Tea), b (Cookies) (member status)
3. Verify exactly one unit each of a, b, c, e, f in the box
4. Use seal() command when all requirements are met

## Cautions
- Strictly enforce "exactly one unit" requirement for all required items
- Avoid adding items not mandated by active rules (d, x, y, etc.)
- Verify all attribute conditions are met before sealing
- Do not add duplicate items even if multiple rules apply

Current observations and environment feedback always override this skill.