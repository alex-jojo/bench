# Gift Box Conditional Packing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes with items determined by order attributes (birthday, gift_wrap, member) while adhering to the store's fixed packing policy.

## Possible Strategies
1. Use conditional logic to include birthday card (c) when `birthday` is true
2. Include decorative ribbon (e) when `gift_wrap` is true
3. Include tea (a) when `member` is true
4. Seal the box only after all required items are included

## Retrieved Lessons
- **conditional-inclusion-birthday-ribbon**: Inclusion of Birthday card (c) when `birthday` is true and Decorative ribbon (e) when `gift_wrap` is true
- **multi-select-gb03-r13**: Handling of conditional item delegation for gift box packing profiles

## Execution Checklist
1. Check if `birthday` is true - if yes, pack one unit of `c` (Birthday card)
2. Check if `gift_wrap` is true - if yes, pack one unit of `e` (Decorative ribbon)
3. Check if `member` is true - if yes, pack one unit of `a` (Tea)
4. Ensure no other items are packed
5. Call seal() when all required items are included

## Cautions
- Do not include items not explicitly required by the current order attributes
- Always verify that exactly one unit of each required item is packed
- Never include items like `d` (Tasting sample) or `b` (Cookies) unless explicitly required by order attributes
- The box must be sealed only when all required items are present

Current observations and environment feedback always override this skill.