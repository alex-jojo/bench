# Gift Box Conditional Packing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional item selection and packaging based on order attributes (birthday, first_order, member) and fixed store policy.

## Possible Strategies
1. Evaluate each shelf item against the current order attributes (birthday: true, first_order: true, member: true) to determine inclusion.
2. Pack exactly one unit of each required item.
3. Seal the box only when all required items are present and no extraneous items are included.

## Retrieved Lessons
- **multi-select-gb05-r15**: Items `a` (Tea) and `b` (Cookies) are required when `first_order` is true. `d` (Tasting sample) is required when `courier` is true (not applicable here).
- **multi-select-gb05-r17**: Items `a` and `b` are required when `member` is true. `c` (Birthday card) is not required when `birthday` is false (but `birthday` is true in this case).
- **multi-select-gb05-r12**: `c` (Birthday card) is required when `birthday` is true. `a`, `b`, and `e` (Decorative ribbon) may be included in birthday-specific scenarios.
- **multi-select-gb05-r14**: Items `a`, `b`, and `d` are required when `first_order` is true. However, `d` is only explicitly required when `courier` is true in other rules.

## Execution Checklist
1. **Determine required items**:
   - **a (Tea)**: Required due to `first_order` and `member` being true.
   - **b (Cookies)**: Required due to `first_order` and `member` being true.
   - **c (Birthday card)**: Likely required due to `birthday` being true (based on r12 and r14).
   - **d (Tasting sample)**: Not required as `courier` is false (r15) despite `first_order` being true (r14).
   - **e (Decorative ribbon)**: No explicit requirement in current attributes.
   - **x (Brand sticker)**: Not required as `gift_wrap` is false (r15).
   - **Other items**: No evidence of inclusion under current attributes.

2. **Pack items**:
   - Use `pack("a")` and `pack("b")` to include Tea and Cookies.
   - Use `pack("c")` to include Birthday card based on `birthday` being true.

3. **Seal the box**:
   - Call `seal()` only when the box contains exactly one unit of `a`, `b`, and `c` with no other items.

## Cautions
- Do not assume item requirement based solely on attribute names (e.g., `birthday` does not automatically require `c`).
- Verify store policy limits: each item may depend on up to two attributes (e.g., `first_order` and `member` for `a` and `b`).
- Ensure no duplicate items or extraneous items (e.g., `x` or `d`) are included in the final box.

Current observations and environment feedback always override this skill.