# Conditional Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional item selection for gift boxes based on order attributes (courier, gift_wrap, etc.).

## Possible Strategies
Evaluate each shelf item against the order's attributes (courier, gift_wrap, etc.) to determine inclusion, then pack one unit of each required item before sealing.

## Retrieved Lessons
- **conditional-item-inclusion-based-on-order-attributes**: Provides the core logic for evaluating item inclusion based on order attributes.
- **multi-select-gb11-r09**: Suggests that gift_wrap: true requires decorative ribbon (e), and courier: true may require cushioning pad (f).
- **multi-select-gb11-r07**: Indicates that courier: true may require tea (a), cookies (b), and cushioning pad (f), though this may depend on other attributes.
- **multi-select-gb11-r19**: Confirms that gift_wrap: true requires cookies (b) and decorative ribbon (e), but these may depend on other attributes like first_order.

## Execution Checklist
1. **Analyze order attributes**: Confirm `courier: true` and `gift_wrap: true` (others are false).
2. **Map items to required attributes**:
   - **e (Decorative ribbon)**: Required when `gift_wrap: true` (from r09, r19).
   - **f (Extra cushioning pad)**: Required when `courier: true` (from r07, r09).
   - **b (Cookies)**: Possibly required when `gift_wrap: true` (from r19), but uncertain without `first_order: true`.
   - **a (Tea)**: Possibly required when `courier: true` (from r07), but uncertain without additional attributes.
3. **Pack required items**:
   - Use `pack("e")` for decorative ribbon (required by gift_wrap).
   - Use `pack("f")` for cushioning pad (required by courier).
4. **Avoid unneeded items**:
   - Exclude items like `a`, `b`, `c`, `d`, `x`, `y` unless explicitly required by attributes.
5. **Seal the box**: Call `seal()` only when exactly one unit of each required item (e, f) is present, with no other items.

## Cautions
- Do not assume item inclusion based solely on item names (e.g., "Birthday card" is not required here despite the word "gift").
- The packing policy may have non-intuitive rules (e.g., courier might require padding but not always).
- Must strictly adhere to the "exactly one unit" rule for required items.
- Avoid including items not explicitly tied to the current attributes (e.g., `a`, `b`, `c`, `d`, `x`, `y` are not required here).

Current observations and environment feedback always override this skill.