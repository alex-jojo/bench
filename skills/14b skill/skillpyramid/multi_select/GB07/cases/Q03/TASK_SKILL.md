# Attribute-Driven Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional item inclusion for gift boxes based on order attributes (member, birthday, first_order)

## Possible Strategies
1. Evaluate order attributes to determine required items using attribute-driven rules
2. Pack exactly one unit of each required item
3. Seal the box when all requirements are met

## Retrieved Lessons
- **attribute-driven-item-inclusion-schema**: Items are conditionally included based on order attributes (member, birthday, first_order, gift_wrap, courier)
- **multi-select-gb07-r04**: When member=true, items a (Tea), b (Cookies), and d (Tasting sample) are required
- **multi-select-gb07-r11**: When birthday=true, item c (Birthday card) is required
- **multi-select-gb07-r20**: Items e (Decorative ribbon) and f (Extra cushioning pad) are only required when gift_wrap=true or courier=true respectively

## Execution Checklist
1. Check order attributes: member=true, birthday=true, first_order=true, gift_wrap=false, courier=false
2. Pack items required by active attributes:
   - Pack a (Tea) for member=true
   - Pack b (Cookies) for member=true
   - Pack d (Tasting sample) for member=true
   - Pack c (Birthday card) for birthday=true
3. Do not pack items required by inactive attributes:
   - Skip e (Decorative ribbon) as gift_wrap=false
   - Skip f (Extra cushioning pad) as courier=false
4. Seal the box after packing all required items

## Cautions
- Only include items explicitly required by active attributes
- Never assume items are required unless justified by order attributes
- Strictly adhere to the two-attribute limit per item
- Verify final box contents against order attributes before sealing

Current observations and environment feedback always override this skill.