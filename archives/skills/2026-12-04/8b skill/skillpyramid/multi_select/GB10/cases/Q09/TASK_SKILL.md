# Gift Box Packing Rules with Conditional Item Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required shelf items based on order attributes, pack exactly one unit of each required item, and seal the box when all conditions are met.

## Possible Strategies
1. Evaluate order attributes: birthday, gift_wrap, member, first_order, and courier.
2. Use conditional logic to identify required items:
   - **Birthday (true)**: Include `c` (Birthday card).
   - **Gift Wrap (true)**: Include `a` (Tea), `b` (Cookies), `e` (Ribbon), `f` (Cushioning pad).
   - **Member (true)**: Include `x` (Brand sticker).
   - **First Order (true)**: Include `b` (Cookies) and `d` (Tasting sample).
   - **Courier (true)**: Include `f` (Cushioning pad) and `y` (Coaster).
3. Pack each required item once using `pack(item)`.
4. Seal the box only after confirming it contains exactly the required items (no extras, no omissions).

## Retrieved Lessons
- **conditional-item-inclusion**: Items are included based on attribute-specific rules (e.g., `c` for birthday, `a`/`b`/`e`/`f` for gift_wrap).
- **multi-select-gb10-r16**: Pack items from the conditional-item-inclusion output list.
- **multi-select-gb10-r18**: Courier adds `f` and `y`; first_order adds `d`; member adds `x`.

## Execution Checklist
- **Check order attributes**: Confirm `birthday`, `gift_wrap`, `member`, `first_order`, and `courier` are all true.
- **Pack required items**:
  - Call `pack("a")`, `pack("b")`, `pack("c")`, `pack("d")`, `pack("e")`, `pack("f")`, `pack("x")`, `pack("y")` in any order.
- **Verify box contents**: Ensure no unneeded items are included (e.g., no duplicates beyond required items).
- **Seal the box**: Call `seal()` only after confirming the box contains exactly the required items.

## Cautions
- **Avoid extra items**: Do not pack items not specified by the conditional rules.
- **Reserve one call for sealing**: Ensure 1 call remains after packing all required items.
- **Handle overlaps**: Items like `b` and `f` may be included via multiple attributes but should only be packed once.
- **Use exact shelf IDs**: Only use item IDs `a`, `b`, `c`, `d`, `e`, `f`, `x`, `y` as defined in the shelf list.

Current observations and environment feedback always override this skill.