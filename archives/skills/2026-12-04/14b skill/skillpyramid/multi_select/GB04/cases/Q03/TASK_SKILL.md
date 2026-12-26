# Gift Box Packing Policy Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items for gift box packing based on order attributes (birthday: true, first_order: true, member: true) using the store's policy that allows up to two attribute conditions per item.

## Possible Strategies
1. Use attribute-based inclusion rules from retrieved skills:
   - Include birthday card (c) when birthday is true
   - Include Tea (a) and Tasting sample (d) when first_order is true
   - Include Cookies (b) when member is true
2. Exclude items not tied to any attribute conditions (e.g., e, f, x, y)

## Retrieved Lessons
- Include birthday card (c) when birthday is true (from multi-select-gb04-r08, r11, r15, r18)
- Include Tea (a) and Tasting sample (d) when first_order is true (from multi-select-gb04-r15, r02)
- Include Cookies (b) when member is true (from multi-select-gb04-r15, r02)

## Execution Checklist
1. Check order attributes: birthday=true, first_order=true, member=true, gift_wrap=false, courier=false
2. Pack required items:
   - Pack `a` (Tea) for first_order=true
   - Pack `b` (Cookies) for member=true
   - Pack `c` (Birthday card) for birthday=true
   - Pack `d` (Tasting sample) for first_order=true
3. Do not pack items not tied to any attribute conditions (e, f, x, y)
4. Seal the box when all required items are included (a, b, c, d)

## Cautions
- Only include items explicitly tied to order attributes (birthday, first_order, member)
- Do not assume requirements for items not mentioned in policy rules
- Strictly follow the store's fixed policy that allows up to two attribute conditions per item

Current observations and environment feedback always override this skill.