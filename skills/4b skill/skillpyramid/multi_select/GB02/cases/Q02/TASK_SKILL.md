# Gift Box Packing Policy for Birthday and First Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for a birthday and first-order purchase, ensuring the box is sealed only when it contains the correct items.

## Possible Strategies
1. **Identify required items** based on the order attributes: `birthday` (true) and `first_order` (true). 
2. **Pack** items that are required by these attributes. 
3. **Seal** the box only after confirming it contains exactly one unit of each required item and no extras.

## Retrieved Lessons
- **gift-box-packing-policy**: Items are packed based on attribute conditions, sealed only when exactly one unit of each required item is present.
- **multi-select-gb02-r10**: For birthday and first_order, required items include `c` (Birthday card), `a` (Tea), and `b` (Cookies).

## Execution Checklist
1. **Check attributes**: Confirm `birthday` is true and `first_order` is true.
2. **Pack required items**:
   - `a` (Tea) is required for `first_order` = true.
   - `b` (Cookies) is required for `first_order` = true.
   - `c` (Birthday card) is required for `birthday` = true.
3. **Verify box contents**:
   - Ensure the box contains exactly one unit of `a`, `b`, and `c`.
   - No other items (e.g., `x`, `e`, `f`, `y`, `d`) should be present.
4. **Seal the box**:
   - Call `seal()` only after confirming the box meets the criteria.

## Cautions
- **Avoid extra items**: Do not pack items like `x` (Brand sticker) or `e` (Decorative ribbon) unless explicitly required by attributes.
- **Attribute precedence**: If multiple attributes apply, prioritize those explicitly linked to the item (e.g., `first_order` for `a` and `b`).
- **Sealing condition**: Sealing is mandatory only when the box contains exactly one unit of each required item and no others. Failure to meet this results in `task_success: false`.

Current observations and environment feedback always override this skill.