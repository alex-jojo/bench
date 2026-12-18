# Gift Box Packing by Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on `gift_wrap`, `birthday`, and `member` attributes, then seal the box.

## Possible Strategies
1. **Check** if `gift_wrap` is true (required for core items).
2. **Check** if `birthday` is true (adds birthday card).
3. **Pack** required items: `a` (Tea), `b` (Cookies), `c` (Birthday card), `d` (Tasting sample), `e` (Decorative ribbon), `f` (Extra cushioning pad) when `gift_wrap` and `birthday` are true.
4. **Reserve** one call to seal the box after confirming all required items are included.

## Retrieved Lessons
- **Core gift wrapping items** (`a`, `b`, `f`) are required when `gift_wrap` is true (from `pack-a-b-f-for-gift-wrap`).
- **Birthday card** (`c`) is required when `birthday` is true (from `multi-select-gb10-r17`).
- **Tasting sample** (`d`) and **decorative ribbon** (`e`) are required when `gift_wrap` is true (from `multi-select-gb10-r17`).

## Execution Checklist
- **Verify** `gift_wrap` is true and `birthday` is true.
- **Pack** `a` (Tea) if `gift_wrap` is true.
- **Pack** `b` (Cookies) if `gift_wrap` is true.
- **Pack** `c` (Birthday card) if `birthday` is true.
- **Pack** `d` (Tasting sample) if `gift_wrap` is true.
- **Pack** `e` (Decorative ribbon) if `gift_wrap` is true.
- **Pack** `f` (Extra cushioning pad) if `gift_wrap` is true.
- **Seal** the box only after confirming exactly these items are included and no extras are present.

## Cautions
- **Avoid** adding items not explicitly required by attributes (e.g., `x`, `y`).
- **Reserve** at least one call for sealing.
- **Ensure** no duplicates or missing items in the final box.