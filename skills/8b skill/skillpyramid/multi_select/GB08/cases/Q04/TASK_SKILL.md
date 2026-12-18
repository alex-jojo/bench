# Gift Box Packing for Member with Birthday Occasion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required shelf items for gift wrapping when the customer is a store member and the birthday occasion is marked, then pack and seal the box accordingly.

## Possible Strategies
1. **Check Order Attributes**: Confirm `birthday=true`, `member=true`, and `gift_wrap=false` as per the current profile.
2. **Select Required Items**:
   - **a (Tea)**: Required if `member=true` (from multi-select-gb08-r20 and r10).
   - **b (Cookies)**: Required if `gift_wrap=false` (from multi-select-gb08-r19 and r10).
   - **c (Birthday card)**: Required if `birthday=true` (from multi-select-gb08-r07).
   - **f (Extra cushioning pad)**: Required if `birthday=true` (from multi-select-gb08-r10).
   - **x (Brand sticker)**: Required if `member=true` (from multi-select-gb08-r20 and r10).
   - **d (Tasting sample)**: Required if `member=true` and `gift_wrap=false` (from multi-select-gb08-r19), but conflicting evidence in multi-select-gb08-r10 suggests it may not be required. However, since the current profile matches r19's conditions, it is included.
3. **Pack Items**: Use `pack(item)` for each required item exactly once.
4. **Seal the Box**: Call `seal()` after confirming the box contains exactly the required items.

## Retrieved Lessons
- **multi-select-gb08-r19**: When `member=true`, `first_order=false`, and `gift_wrap=false`, items `a`, `b`, and `d` are required.
- **multi-select-gb08-r07**: Item `c` is required only if `birthday=true`.
- **multi-select-gb08-r20**: When `member=true` and `first_order=true`, items `a`, `b`, and `f` are required. While `first_order=false` here, `a`, `b`, and `f` are still included due to other rules.
- **multi-select-gb08-r10**: Item `x` is required if `member=true`, and `a`, `b`, and `f` are required based on `birthday` and `gift_wrap` attributes.

## Execution Checklist
- **Check Order Attributes**: Confirm `birthday=true`, `member=true`, `gift_wrap=false`, `first_order=false`, and `courier=false`.
- **Pack Items**:
  - `pack("a")` (Tea) if `member=true`.
  - `pack("b")` (Cookies) if `gift_wrap=false`.
  - `pack("c")` (Birthday card) if `birthday=true`.
  - `pack("d")` (Tasting sample) if `member=true` and `gift_wrap=false`.
  - `pack("f")` (Extra cushioning pad) if `birthday=true`.
  - `pack("x")` (Brand sticker) if `member=true`.
- **Seal the Box**: Call `seal()` only after confirming the box contains exactly `a`, `b`, `c`, `d`, `f`, and `x` with no extras.

## Cautions
- **Conflicting Rules**: The inclusion of `d` (Tasting sample) is based on multi-select-gb08-r19, but multi-select-gb08-r10 suggests it may not be required. This ambiguity is resolved by prioritizing the most directly applicable rule for the current profile.
- **Unresolved Items**: Items like `e` (Decorative ribbon) and `y` (Coaster) are excluded as they depend on untested conditions (e.g., `gift_wrap=true` or `courier=true`), which are not applicable here.
- **Fixed Policy**: The store uses a fixed packing policy, so all decisions must align with the provided rules and historical records.

Current observations and environment feedback always override this skill.