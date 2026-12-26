# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items based on order attributes (birthday, first_order, gift_wrap) and pack them according to store policy.

## Possible Strategies
Evaluate each shelf item against order attributes to determine inclusion, then pack one unit of each required item and seal the box.

## Retrieved Lessons
- **multi-select-gb09-r16**: When `first_order` is true, items a (Tea) and b (Cookies) are required. Items c, d, e, x, y are not required unless other attributes (e.g., `birthday`, `gift_wrap`) are true.
- **multi-select-gb09-r08**: When `gift_wrap` is true, item e (Decorative ribbon) is required. When `first_order` is true, item d (Tasting sample) is required.
- **multi-select-gb09-r06**: When `birthday` is true, item c (Birthday card) is required. Absence of this item contributed to task failure in R06.
- **multi-select-gb09-r19**: When `birthday` is true, items a (Tea), b (Cookies), and c (Birthday card) are required. Item d (Tasting sample) is explicitly excluded when `birthday` is true.
- **multi-select-gb09-r20**: When `first_order` is true, items a (Tea) and b (Cookies) are required. Item y (Coaster) is never included.

## Execution Checklist
1. Check order attributes:
   - `birthday`: true → include item c (Birthday card)
   - `first_order`: true → include items a (Tea) and b (Cookies)
   - `gift_wrap`: true → include item e (Decorative ribbon)
2. Pack one unit of each required item (a, b, c, e).
3. Avoid items not explicitly required by the order attributes (d, x, y, f).
4. Seal the box only when all required items are present and no extras.

## Cautions
- Do not assume item requirements based on name alone; must evaluate against order attributes.
- Courier-related items (f) are not needed when `courier` is false.
- First_order may influence item selection but requires explicit policy confirmation.
- Ensure no unneeded items (d, x, y) are included based on historical failures.

Current observations and environment feedback always override this skill.