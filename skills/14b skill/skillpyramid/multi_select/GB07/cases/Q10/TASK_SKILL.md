# Attribute-Driven Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional item selection for gift boxes based on order attributes (member, birthday, courier).

## Possible Strategies
1. Use attribute-driven inclusion rules from historical patterns:
   - Member=true → Tea (a), Cookies (b), Tasting sample (d)
   - Birthday=true → Birthday card (c)
   - Courier=true → Extra cushioning pad (f)
2. Combine required items from all applicable attributes
3. Seal box containing exactly one unit of each required item

## Retrieved Lessons
- **attribute-driven-item-inclusion-schema**: Establishes that items are conditionally included based on member, birthday, and courier status
- **multi-select-gb07-r04**: Confirms member=true triggers a, b, d
- **multi-select-gb07-r11**: Confirms courier=true triggers f
- **multi-select-gb07-r17**: Confirms birthday=true triggers c

## Execution Checklist
1. Verify order attributes: member=true, birthday=true, courier=true
2. Pack items based on attribute rules:
   - Pack `a` (Tea) for member=true
   - Pack `b` (Cookies) for member=true
   - Pack `d` (Tasting sample) for member=true
   - Pack `c` (Birthday card) for birthday=true
   - Pack `f` (Extra cushioning pad) for courier=true
3. Ensure no items are packed that don't match any attribute rule
4. Seal the box when exactly one unit of each required item is present

## Cautions
- Do not include items unless explicitly required by an attribute
- Courier delivery may require protective items not explicitly listed in facts
- Member status might trigger non-obvious item inclusions
- Gift wrap status (false here) affects ribbon inclusion logic

Current observations and environment feedback always override this skill.