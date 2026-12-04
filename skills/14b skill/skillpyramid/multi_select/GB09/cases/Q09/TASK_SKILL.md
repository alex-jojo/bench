# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional item selection for gift box packing based on order attributes (birthday, member, first_order, gift_wrap, courier).

## Possible Strategies
1. Evaluate each shelf item against the order's attributes using the store's fixed packing policy.
2. Pack exactly one unit of each required item.
3. Seal the box when all required items are packed.

## Retrieved Lessons
- **multi-select-gb09-r09**: Items a (Tea), b (Cookies), and f (Extra cushioning pad) are required when courier: true. Item e (Decorative ribbon) is not required under similar conditions.
- **multi-select-gb09-r16**: Items a (Tea) and b (Cookies) are required when first_order: true.
- **multi-select-gb09-r18**: Items a (Tea), b (Cookies), and f (Extra cushioning pad) are required when first_order: true and courier: true.
- **multi-select-gb09-r20**: Item y (Coaster) is not required when gift_wrap: true.

## Execution Checklist
1. **Check order attributes**:
   - birthday: true
   - member: true
   - first_order: true
   - gift_wrap: true
   - courier: true

2. **Determine required items**:
   - **a (Tea)**: Required due to first_order: true.
   - **b (Cookies)**: Required due to first_order: true.
   - **c (Birthday card)**: Likely required due to birthday: true and gift_wrap: true (policy allows up to two attributes).
   - **f (Extra cushioning pad)**: Required due to courier: true.
   - **e (Decorative ribbon)**: Not required (based on r09 and r15 patterns).
   - **d (Tasting sample)**, **x (Brand sticker)**, **y (Coaster)**: Not required (no evidence of inclusion under these attributes).

3. **Pack items**:
   - Use `pack("a")`, `pack("b")`, `pack("c")`, and `pack("f")` to add one unit of each required item.

4. **Seal the box**:
   - Confirm the box contains exactly one unit of a, b, c, and f with no extras.
   - Use `seal()` to finalize.

## Cautions
- The exact inclusion criteria for item c (Birthday card) may depend on both birthday and gift_wrap attributes, but this is inferred from limited data.
- Avoid including items not explicitly required (e.g., d, e, x, y) based on retrieved skill patterns.
- Always verify against the store's fixed packing policy, which may not be fully captured by historical examples.

Current observations and environment feedback always override this skill.