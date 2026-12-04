# Gift Box Packing for Profile-04

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Gift box packing for customers with `birthday=true` and `first_order=true` attributes, ensuring exactly one unit of each required item is packed.

## Possible Strategies
Determine required items using the store's packing policy tied to customer attributes. Pack each required item exactly once, then seal the box.

## Retrieved Lessons
- **multi-select-gb09-r16**: When `first_order=true`, items `a` (Tea) and `b` (Cookies) are required. Other items (`c`, `d`, `e`, `f`, `x`, `y`) are not required under observed conditions (`birthday=false`, `member=false`, `gift_wrap=false`, `courier=false`). This aligns with the current profile (`first_order=true`, but `birthday=true` is not explicitly addressed in this rule).
- **multi-select-gb09-r06**: When `birthday=true`, items `a`, `b`, and `d` (Tasting sample) are required. However, this rule was derived from a different profile (`first_order` status unspecified).
- **multi-select-gb09-r18**: When `first_order=true`, items `a` and `b` are required. If `courier=true`, item `f` is also required. Since `courier=false` in the current profile, `f` is not required.

## Execution Checklist
1. **Identify required items**:
   - Pack `a` (Tea) and `b` (Cookies) because `first_order=true` (per multi-select-gb09-r16 and multi-select-gb09-r18).
   - Do **not** pack `d` (Tasting sample) unless explicitly required by `birthday=true` (no definitive rule from retrieved skills confirms this).
   - Do **not** pack any other items (`c`, `e`, `f`, `x`, `y`) as they are not required under the current conditions (`birthday=true`, `first_order=true`, `gift_wrap=false`, `courier=false`).

2. **Pack items**:
   - Use `pack("a")` and `pack("b")` to include Tea and Cookies.
   - Avoid packing any other items to prevent task failure due to over-packing.

3. **Seal the box**:
   - Call `seal()` only after confirming the box contains exactly one unit of `a` and `b` and no other items.

## Cautions
- **Policy ambiguity**: The store's packing policy is not explicitly provided. Item selection is inferred from historical records, which may not fully capture all conditions (e.g., whether `birthday=true` influences item inclusion beyond `first_order=true`).
- **Overgeneralization risk**: Do not assume additional items (e.g., `d`) are required unless explicitly confirmed by the packing policy or historical data.
- **Single-example limitations**: Rules derived from historical records (e.g., multi-select-gb09-r16) apply only to the observed conditions in those records and may not generalize to all combinations of attributes.

Current observations and environment feedback always override this skill.