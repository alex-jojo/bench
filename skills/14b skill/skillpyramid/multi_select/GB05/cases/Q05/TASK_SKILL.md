# Gift Box Policy Execution (Profile: Gift Wrap)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box according to a fixed policy for orders with gift wrap enabled, ensuring exactly one unit of each required item is included.

## Possible Strategies
1. Identify required items using order attributes (gift_wrap: true, courier: false, etc.).
2. Pack each required item exactly once.
3. Seal the box only when all required items are included and no extras are present.

## Retrieved Lessons
- **multi-select-gb05-r15** (keyword alignment): When `gift_wrap` is true, **x (Brand sticker)** is not required. This aligns with the current order's `gift_wrap: true` attribute.
- **multi-select-gb05-r08** (sealing protocol): When `gift_wrap` is true, **e (Decorative ribbon)** is required. This directly applies to the current order.
- **multi-select-gb05-r10** (always required items): **a (Tea)** and **b (Cookies)** are always required regardless of other attributes, even when `member` or `first_order` are false.

## Execution Checklist
1. **Check order attributes**: Confirm `gift_wrap: true`, `courier: false`, `birthday: false`, `member: false`, and `first_order: false`.
2. **Determine required items**:
   - **a (Tea)**: Always required (per multi-select-gb05-r10).
   - **b (Cookies)**: Always required (per multi-select-gb05-r10).
   - **e (Decorative ribbon)**: Required when `gift_wrap: true` (per multi-select-gb05-r08).
   - **x (Brand sticker)**: Excluded when `gift_wrap: true` (per multi-select-gb05-r15).
3. **Pack items**:
   - Use `pack("a")`, `pack("b")`, and `pack("e")` to include required items.
   - Avoid packing **x**, **c**, **d**, **f**, **y** (not required under current attributes).
4. **Seal the box**:
   - Use `seal()` only when the box contains exactly one unit of **a**, **b**, and **e** and no other items.

## Cautions
- **Policy ambiguity**: Some items (e.g., `d`, `f`) may be required under untested conditions (e.g., `courier: true`). Rely strictly on confirmed rules from the current order's attributes.
- **Avoid assumptions**: Do not infer item requirements from names (e.g., "gift wrap" does not automatically require specific items unless explicitly linked in the policy).
- **Single example limitations**: The current skill is based on limited historical data. Future orders may require adjustments if new rules emerge.

Current observations and environment feedback always override this skill.