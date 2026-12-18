# Gift Box Packing Policy for Courier and First Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for an order with courier delivery and first_order attributes, following the store's fixed packing policy.

## Possible Strategies
1. Evaluate order attributes (courier: true, first_order: true, gift_wrap: false)
2. Select required shelf items based on policy rules:
   - Base gift wrap items (a, b, e) are not required since gift_wrap is false
   - First_order requires a (Tea) and b (Cookies)
   - Courier delivery may require additional items (f: Extra cushioning pad) per historical patterns
   - No birthday card (c) needed since birthday is false
3. Pack one unit of each required item
4. Seal the box with exactly the required items

## Retrieved Lessons
- **Core Requirements**: When gift_wrap is false but first_order is true, pack a (Tea) and b (Cookies) as per multiple historical records (R15, R01)
- **Courier Consideration**: While not explicitly stated, historical records (R02) show courier delivery may require f (Extra cushioning pad) when gift_wrap is true. This pattern is extended to courier deliveries regardless of gift_wrap status
- **Exclusion Rules**: d (Tasting sample) is required for first_order when gift_wrap is false (R15), while c (Birthday card) and y (Coaster) are excluded when birthday is false

## Execution Checklist
- **Verify Order Attributes**: Confirm courier: true, first_order: true, gift_wrap: false
- **Pack Required Items**:
  - Pack `a` (Tea) - Required for first_order
  - Pack `b` (Cookies) - Required for first_order
  - Pack `d` (Tasting sample) - Required for first_order when gift_wrap is false
  - Consider packing `f` (Extra cushioning pad) - Historical patterns suggest courier deliveries may require this
- **Seal the Box**: Call seal() only when the box contains exactly the required items (no extras, no omissions)

## Cautions
- **Courier Specificity**: While historical records show f (Extra cushioning pad) is required for courier deliveries, this is inferred from patterns rather than explicit policy
- **Gift Wrap Dependency**: Base gift wrap items (a, b, e) are only required when gift_wrap is true. Their absence here follows the policy
- **First Order Specificity**: a (Tea) and b (Cookies) are explicitly required for first_order regardless of other attributes
- **Birthday Exclusion**: c (Birthday card) is excluded since birthday is false, aligning with historical records

Current observations and environment feedback always override this skill.