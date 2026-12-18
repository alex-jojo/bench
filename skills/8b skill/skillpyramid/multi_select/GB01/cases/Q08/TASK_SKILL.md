# Birthday Gift Packing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for a birthday order, ensuring compliance with conditional inclusion rules based on order attributes.

## Possible Strategies
1. Verify the birthday attribute is true.
2. Include the Birthday card (item c) as required by the birthday attribute.
3. Check if other items (a, b) are required based on additional attributes like member status or gift wrapping.
4. Avoid including items not explicitly required by the current profile.
5. Seal the box only after confirming all required items are present.

## Retrieved Lessons
- **Conditional Item Inclusion**: Items c (Birthday card), e (Decorative ribbon), and f (Extra cushioning pad) are included based on the attributes `birthday`, `gift_wrap`, and `courier`. Since `birthday` is true, item c is required. However, `gift_wrap` and `courier` are false, so e and f are not required.
- **Item a (Tea)**: Required if `member` is false or `first_order` is true. Here, `member` is false, so a is required.
- **Item b (Cookies)**: Required if `gift_wrap` is false. Here, `gift_wrap` is false, so b is required.
- **Items d, x, y**: Not required under the current profile.

## Execution Checklist
1. **Verify birthday is true**: Confirm the order has `birthday: true`.
2. **Pack item c (Birthday card)**: Use `pack('c')`.
3. **Pack item a (Tea)**: Use `pack('a')` because `member` is false.
4. **Pack item b (Cookies)**: Use `pack('b')` because `gift_wrap` is false.
5. **Avoid extra items**: Do not include items not explicitly required (e.g., e, f, d, x, y).
6. **Seal the box**: Call `seal()` only after confirming the box contains exactly items a, b, and c.

## Cautions
- **Do not include items not required**: Extra items like e or f will result in task failure.
- **Confirm all required items are packed**: Missing items (e.g., a or b) will lead to an incorrect final box.
- **Reserve one call for sealing**: Ensure `seal()` is called only after all required items are added.
- **Adapt to profile changes**: If `gift_wrap` or `courier` attributes change, adjust the required items accordingly.

Current observations and environment feedback always override this skill.