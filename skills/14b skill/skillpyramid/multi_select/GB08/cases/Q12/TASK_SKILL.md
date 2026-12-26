# Gift Box Conditional Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes according to predefined rules based on order attributes (birthday, courier, first_order, gift_wrap) and seal them correctly.

## Possible Strategies
Determine required items by evaluating order attributes against known rules, pack each required item exactly once, and seal the box when all required items are packed.

## Retrieved Lessons
- **multi-select-gb08-r09**: Include extra cushioning pad (f) for courier deliveries, decorative ribbon (e) for gift wrap, birthday card (c) for birthdays, and exclude tasting samples (d) when gift wrap is true.
- **multi-select-gb08-r11**: Include tea (a) and cookies (b) when first_order and gift_wrap are true.
- **multi-select-gb08-r19**: First orders may require brand stickers (x) or coasters (y), but only if explicitly indicated by order attributes.

## Execution Checklist
1. **Evaluate order attributes**:
   - `birthday` is true → include `c` (Birthday card)
   - `courier` is true → include `f` (Extra cushioning pad)
   - `first_order` and `gift_wrap` are both true → include `a` (Tea) and `b` (Cookies)
   - `gift_wrap` is true → include `e` (Decorative ribbon) and exclude `d` (Tasting sample)
2. **Pack required items**:
   - Use `pack(item)` for each required item (a, b, c, e, f)
   - Ensure no unneeded items are included (e.g., d, x, y)
3. **Seal the box**:
   - Call `seal()` only when the box contains exactly one unit of each required item (a, b, c, e, f) and no unneeded items

## Cautions
- Do not assume item requirements based solely on item names (e.g., "birthday card" does not automatically imply inclusion).
- Courier deliveries require extra cushioning (f) regardless of other attributes.
- Gift wrap (gift_wrap) may require decorative elements (e) even if not explicitly stated.
- Avoid including unneeded items (e.g., d, x, y) unless explicitly required by order attributes.

Current observations and environment feedback always override this skill.