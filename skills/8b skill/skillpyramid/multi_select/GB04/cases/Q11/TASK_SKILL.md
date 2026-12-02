# Gift Box Conditional Packing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on order attributes (gift_wrap, member, courier) and seal the box according to the store's fixed packing policy.

## Possible Strategies
1. Evaluate each shelf item against order attributes using conditional logic
2. Pack required items based on attribute combinations
3. Seal the box only when all required items are included and no extras exist

## Retrieved Lessons
- **conditional-item-inclusion-based-on-attributes**: Items are included based on specific attribute combinations:
  - Tea (a) and Cookies (b) require member=true
  - Tasting sample (d) and Decorative ribbon (e) require gift_wrap=true
  - Extra cushioning pad (f) and Coaster (y) require courier=true
- **multi-select-gb04-r11**: Courier delivery adds mandatory items d (Tasting sample) and y (Coaster)
- **multi-select-gb04-r15**: Member status adds Cookies (b) when first_order=false

## Execution Checklist
- **Verify order attributes**: Confirm member=true, gift_wrap=true, courier=true
- **Check item requirements**:
  - Pack 'a' (Tea) because member=true
  - Pack 'b' (Cookies) because member=true
  - Pack 'd' (Tasting sample) because gift_wrap=true
  - Pack 'e' (Decorative ribbon) because gift_wrap=true
  - Pack 'f' (Extra cushioning pad) because courier=true
  - Pack 'y' (Coaster) because courier=true
- **Confirm no extras**: Ensure only required items are included
- **Seal the box**: Call seal() when box contains exactly [a, b, d, e, f, y]

## Cautions
- Do not include items not specified in the conditional rules
- Verify courier-specific items (d, y) are always included when courier=true
- Avoid packing items like 'c' (Birthday card) or 'x' (Brand sticker) unless explicitly required by attributes
- Reserve one call to seal the box after confirming all required items are included

Current observations and environment feedback always override this skill.