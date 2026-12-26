# Gift Box Packing Policy (Conditional)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes according to order attributes (birthday, member, first_order, courier) with conditional item inclusion rules derived from historical patterns.

## Possible Strategies
1. Evaluate each shelf item against the current order attributes
2. Apply conditional inclusion rules from retrieved skills:
   - Birthday: true → include c (Birthday card)
   - Member: true → include x (Brand sticker)
   - Courier: true → include f (Extra cushioning pad)
   - First_order: false → include a (Tea) and b (Cookies)
3. Seal only when all required items are packed

## Retrieved Lessons
- **multi-select-gb06-r13**: Birthday attribute explicitly triggers inclusion of Birthday card (item c)
- **multi-select-gb06-r16**: Member status (true) requires Brand sticker (item x)
- **multi-select-gb06-r18**: Courier delivery (true) requires Extra cushioning pad (item f)
- **multi-select-gb06-r15**: When first_order: false, include Tea (a) and Cookies (b)

## Execution Checklist
1. Confirm order attributes: birthday=true, member=true, courier=true, first_order=false
2. Pack items based on these rules:
   - [pack("a")] Tea (required by first_order: false)
   - [pack("b")] Cookies (required by first_order: false)
   - [pack("c")] Birthday card (required by birthday: true)
   - [pack("f")] Extra cushioning pad (required by courier: true)
   - [pack("x")] Brand sticker (required by member: true)
3. Verify box contains exactly [a, b, c, f, x] with no duplicates or extra items
4. [seal()] when all required items are included

## Cautions
- Do not assume item requirements based solely on attribute names
- Courier delivery may require padding items (item f)
- Member status may interact with other attributes
- Birthday attribute specifically triggers birthday card inclusion
- First_order: false triggers inclusion of a and b despite not being a "first order"

Current observations and environment feedback always override this skill.