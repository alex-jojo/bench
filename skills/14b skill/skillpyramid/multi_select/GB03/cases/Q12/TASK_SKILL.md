# Gift Box Packing with Conditional Item Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box with items determined by order attributes (birthday, member, first_order, gift_wrap, courier) using conditional inclusion rules, then seal the box.

## Possible Strategies
1. Evaluate each shelf item against the order's attributes using conditional logic
2. Pack exactly one unit of each required item based on attribute matches
3. Seal the box only when all required items are included and no extraneous items exist

## Retrieved Lessons
- From multi-select-gb03-r12: When `first_order` is true, items a (Tea), b (Cookies), and d (Tasting sample) are required
- From multi-select-gb03-r09: When `courier` is true, item f (Extra cushioning pad) is required
- From multi-select-gb03-r07: Items c (Birthday card) and e (Decorative ribbon) are conditionally included based on `birthday` and `gift_wrap` attributes respectively

## Execution Checklist
1. Confirm current order attributes: `first_order: true`, `courier: true`, `birthday: false`, `gift_wrap: false`, `member: false`
2. Pack items based on these rules:
   - Pack a (Tea), b (Cookies), d (Tasting sample) because `first_order` is true
   - Pack f (Extra cushioning pad) because `courier` is true
   - Do not pack c (Birthday card) because `birthday` is false
   - Do not pack e (Decorative ribbon) because `gift_wrap` is false
   - Exclude all other items (x, y) as they are not conditionally required
3. Ensure exactly one unit of each required item (a, b, d, f) is in the box
4. Seal the box when all required items are present and no unneeded items exist

## Cautions
- Never assume item inclusion based solely on attribute names matching item labels
- Each item depends on at most two attributes - verify all possible combinations
- The conditional-item-inclusion logic must be applied strictly based on current attribute values
- Exclusions are just as important as inclusions for successful packing

Current observations and environment feedback always override this skill.