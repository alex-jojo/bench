# Attribute-Driven Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for the current order and seal the box. The required items are determined by the order attributes: birthday, gift_wrap, and member.

## Possible Strategies
1. Identify required items based on the order attributes:
   - **Birthday**: Pack `c` (Birthday card) when `birthday` is true.
   - **Gift wrap**: Pack `e` (Decorative ribbon) when `gift_wrap` is true.
   - **Member**: Pack `a` (Tea), `b` (Cookies), `f` (Extra cushioning pad), and `x` (Brand sticker) when `member` is true.
2. Ensure exactly one unit of each required item and no extras.
3. Seal the box only when it contains exactly the required items.

## Retrieved Lessons
- **attribute-driven-packing**: Directly maps attributes to items (birthday → `c`, gift_wrap → `e`, member → `a`, `b`, `f`, `x`).
- **multi-select-gb06-r04**: Confirms `c` (birthday), `e` (gift_wrap), and `x` (courier) are required, but courier is false here.
- **multi-select-gb06-r20**: Validates `a` and `b` are required when `gift_wrap` is true.
- **multi-select-gb06-r05**: Indicates `a` is required when `member` is true, overriding other conditions.

## Execution Checklist
1. **Pack** `a` (Tea) if `member` is true.
2. **Pack** `b` (Cookies) if `member` is true.
3. **Pack** `c` (Birthday card) if `birthday` is true.
4. **Pack** `e` (Decorative ribbon) if `gift_wrap` is true.
5. **Pack** `f` (Extra cushioning pad) if `member` is true.
6. **Pack** `x` (Brand sticker) if `member` is true.
7. **Seal** the box only when it contains exactly one unit of each required item and no others.

## Cautions
- **Conflicting conditions**: If multiple attributes apply, prioritize the most specific rule (e.g., `member` overrides `gift_wrap` for `a` and `b`).
- **Unconfirmed requirements**: Items like `x` (Brand sticker) may be required by multiple attributes, but only pack them if their conditions are explicitly met.
- **No extra items**: Ensure the box contains only the required items. Packing unneeded items results in a failed box.
- **Sealing timing**: Seal only after confirming the box has exactly one unit of each required item. Sealing prematurely or with extra items invalidates the box.