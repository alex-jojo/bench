# Gift Box Conditional Packaging

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items to pack in a gift box based on order attributes (member, gift_wrap, etc.) using predefined conditional rules, then seal the box with exactly one unit of each required item.

## Possible Strategies
1. Evaluate each shelf item against conditional inclusion rules based on the current order attributes.
2. Use the `conditional-item-inclusion` shared skill to handle item inclusion for attributes like `birthday`, `gift_wrap`, and `courier`.
3. Pack one unit of each required item as determined by the rules.
4. Seal the box only when all required items are present and no unneeded items are included.

## Retrieved Lessons
- **multi-select-gb03-r20**: Conditional item inclusion delegation for gift packing. Items like a (Tea), b (Cookies), and d (Tasting sample) are included if `member: true` and `first_order: true`. In this case, `first_order: false` so these items are excluded.
- **multi-select-gb03-r09**: Member-specific item inclusion logic. When `member: true` and `gift_wrap: true`, items like e (Decorative ribbon) are included based on `gift_wrap`.
- **multi-select-gb03-r15**: Profile-specific conditional checks for gift wrapping. When `gift_wrap: true`, item e (Decorative ribbon) is included.

## Execution Checklist
1. **Parse Order Attributes**: Confirm the current order has `member: true`, `gift_wrap: true`, `birthday: false`, `first_order: false`, and `courier: false`.
2. **Evaluate Conditional Inclusion**:
   - Use `conditional-item-inclusion` to determine items based on `birthday`, `gift_wrap`, and `courier`.
   - Since `gift_wrap: true`, include **e (Decorative ribbon)**.
   - Since `birthday: false`, exclude **c (Birthday card)**.
   - Since `courier: false`, exclude **f (Extra cushioning pad)**.
   - `first_order: false` excludes **a (Tea)**, **b (Cookies)**, and **d (Tasting sample)** as per r20.
3. **Pack Required Items**: Use `pack("e")` to add one unit of **e (Decorative ribbon)**.
4. **Seal the Box**: Call `seal()` when exactly one unit of each required item is packed and no other items are present.

## Cautions
- Do not assume item requirements based on item names alone; strictly follow conditional rules.
- Verify that exactly one unit of each required item is packed before sealing.
- Avoid adding items not explicitly required by the order attributes (e.g., **y (Coaster)** is excluded unless specific conditions are met).
- If `first_order` or other attributes change, re-evaluate item inclusion rules accordingly.

Current observations and environment feedback always override this skill.