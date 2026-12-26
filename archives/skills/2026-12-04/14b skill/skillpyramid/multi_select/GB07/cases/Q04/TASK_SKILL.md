# Attribute-Based Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional item selection for gift boxes based on order attributes (birthday, member, etc.)

## Possible Strategies
Evaluate each shelf item against the current order's attributes using attribute-driven rules. Pack one unit of each required item before sealing.

## Retrieved Lessons
- **attribute-driven-item-inclusion-schema**: Provides the foundation for conditional item evaluation based on attributes. Items like Tea (a), Cookies (b), and Tasting sample (d) are included when member is true. Birthday card (c) is included when birthday is true.
- **multi-select-gb07-r04**: Demonstrates that when member is true, items a (Tea), b (Cookies), and d (Tasting sample) are included.
- **multi-select-gb07-r11**: Shows execution of "exactly one unit" requirement for required items.

## Execution Checklist
1. Parse current order attributes: birthday=true, member=true, first_order=false, gift_wrap=false, courier=false.
2. Evaluate each shelf item against the packing policy:
   - **a (Tea)**: Required when member=true.
   - **b (Cookies)**: Required when member=true.
   - **c (Birthday card)**: Required when birthday=true.
   - **d (Tasting sample)**: Required when member=true.
   - **e (Decorative ribbon)**: Not required (gift_wrap=false).
   - **f (Extra cushioning pad)**: Not required (courier=false).
   - **x (Brand sticker)**: Not required (no attribute link).
   - **y (Coaster)**: Not required (no attribute link).
3. Pack exactly one unit of each required item (a, b, c, d).
4. Seal the box when all required items are included and no extraneous items are present.

## Cautions
- The packing policy is not explicitly defined, so assumptions about item requirements must be validated against the environment's feedback.
- Avoid over-packing by strictly adhering to attribute-based inclusion rules.
- Ensure no items are included that aren't explicitly required by the current order attributes.

Current observations and environment feedback always override this skill.