# Gift Box Conditional Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional Item Inclusion in Gift Packaging based on order attributes (member, birthday, first_order, gift_wrap, courier)

## Possible Strategies
Evaluate each shelf item against order attributes using a schema-driven approach, applying up to two attribute rules per item to determine inclusion in the box.

## Retrieved Lessons
- **attribute-driven-item-inclusion-schema**: Provides the conditional logic framework for item selection
- **multi-select-gb07-r04**: Demonstrates profile-specific packing strategies for courier/gift wrap/member combinations
- **multi-select-gb07-r11**: Shows handling of gift wrap and member attributes in packaging decisions

## Execution Checklist
1. Evaluate order attributes: member=true, gift_wrap=true, courier=true
2. Apply item-specific inclusion rules:
   - **Tea (a)**: Required when member=true (confirmed in R04)
   - **Cookies (b)**: Required when member=true (confirmed in R04)
   - **Tasting sample (d)**: Required when member=true (confirmed in R04)
   - **Decorative ribbon (e)**: Required when gift_wrap=true (confirmed in R17/R20)
   - **Extra cushioning pad (f)**: Required when courier=true (confirmed in R11)
   - **Birthday card (c)**: Excluded (birthday=false)
   - **Other items (x,y)**: No evidence for inclusion under current attributes
3. Pack exactly one unit of each required item (a, b, d, e, f)
4. Seal the box when all required items are included with no extraneous items

## Cautions
- Must strictly adhere to the "at most two attributes" rule per item
- Courier delivery may require different packaging than pickup
- Gift wrap status affects inclusion of decorative items
- Member status might trigger special items or exclusions
- Single trajectory evidence (e.g., R04) may not confirm universal rules

Current observations and environment feedback always override this skill.