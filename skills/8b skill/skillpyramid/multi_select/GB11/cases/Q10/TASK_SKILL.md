# Gift Box Conditional Packing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required shelf items based on order attributes (birthday, member, courier, gift_wrap, first_order) and pack exactly one unit of each required item before sealing the box.

## Possible Strategies
1. **Identify Required Items**:
   - **Birthday card (c)**: Required when `birthday` is true.
   - **Tea (a)**: Required when `member` is true.
   - **Tasting sample (d)**: Required when `courier` is true or `gift_wrap` is false.
   - **Extra cushioning pad (f)**: Required when `courier` is true.

2. **Packing Process**:
   - Use `pack(item)` for each required item (a, c, d, f).
   - Reserve one call to `seal()` after confirming the box contains exactly the required items.

## Retrieved Lessons
- **Birthday card (c)**: Included when `birthday` is true (from multi-select-gb11-r04 and r15).
- **Tea (a)**: Included when `member` is true (from multi-select-gb11-r01).
- **Tasting sample (d)**: Included when `courier` is true (from multi-select-gb11-r12) or `gift_wrap` is false (from multi-select-gb11-r04).
- **Extra cushioning pad (f)**: Included when `courier` is true (from multi-select-gb11-r12).

## Execution Checklist
- **Verify Order Attributes**: Confirm `birthday`: true, `member`: true, `courier`: true, `gift_wrap`: false, `first_order`: false.
- **Pack Items**:
  - Call `pack("a")` for Tea (member is true).
  - Call `pack("c")` for Birthday card (birthday is true).
  - Call `pack("d")` for Tasting sample (courier is true and gift_wrap is false).
  - Call `pack("f")` for Extra cushioning pad (courier is true).
- **Seal Box**: Call `seal()` only after confirming the box contains exactly the required items (a, c, d, f) with no extraneous items.

## Cautions
- Do not include items not explicitly required by the conditional rules (e.g., `e`, `x`, `y`).
- Ensure no duplicates or missing items in the final box.
- Verify the box contains exactly one unit of each required item before sealing.