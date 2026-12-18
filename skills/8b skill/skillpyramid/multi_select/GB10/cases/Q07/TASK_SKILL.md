# Gift Box Packing for Birthday, First Order, and Gift Wrap

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for a birthday order with gift wrapping and first-time purchase attributes, then seal the box.

## Possible Strategies
1. **Verify** `gift_wrap` is true and `birthday` is true.
2. **Select** required items based on the combination of `gift_wrap` and `birthday` attributes.
3. **Pack** each required item once using `pack(item)`.
4. **Seal** the box after confirming exactly the required items are included.

## Retrieved Lessons
- **Core gift wrap items** (a, b, f) are required when `gift_wrap` is true (from `pack-a-b-f-for-gift-wrap`).
- **Birthday card** (c) is required when `birthday` is true (from `multi-select-gb10-r01` and `multi-select-gb10-r17`).
- **Tasting sample** (d) and **decorative ribbon** (e) are included when both `gift_wrap` and `birthday` are true (from `multi-select-gb10-r17`).
- **Extra cushioning pad** (f) is required for gift wrapping (from `pack-a-b-f-for-gift-wrap`).
- **Other items** (x, y) are not required in this profile.

## Execution Checklist
1. **Check** if `gift_wrap` is true and `birthday` is true.
2. **Pack** item `a` (Tea) if `gift_wrap` is true.
3. **Pack** item `b` (Cookies) if `gift_wrap` is true.
4. **Pack** item `c` (Birthday card) if `birthday` is true.
5. **Pack** item `d` (Tasting sample) if both `gift_wrap` and `birthday` are true.
6. **Pack** item `e` (Decorative ribbon) if both `gift_wrap` and `birthday` are true.
7. **Pack** item `f` (Extra cushioning pad) if `gift_wrap` is true.
8. **Seal** the box only after confirming exactly the required items are included and no extras are present.

## Cautions
- **Avoid** adding items not explicitly required by the attributes (e.g., `x`, `y`).
- **Ensure** no extra copies of required items are packed.
- **Do not** include items based on untested conditions (e.g., `member`, `courier`).
- **Reserve one call** to seal the box after all required items are packed.

Current observations and environment feedback always override this skill.