# Gift Box Packing Rules for Comprehensive Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Packs gift box items for profiles with `gift_wrap: true`, `birthday: true`, `courier: true`, `member: true`, and `first_order: true`, leveraging shared tea and cookies packing.

## Possible Strategies
1. Always include Tea (a) and Cookies (b) as base items.
2. Add Birthday card (c) for `birthday: true`.
3. Add Decorative ribbon (e) and Extra cushioning pad (f) for `gift_wrap: true` and `courier: true`.
4. Add Brand sticker (x) for `member: true`.
5. Add Coaster (y) for `first_order: true`.
6. Seal the box after confirming all required items are included.

## Retrieved Lessons
- **multi-select-gb02-r20**: Confirms `gift_wrap` and `birthday` require ribbon (e) and cushioning (f).
- **multi-select-gb02-r06**: Maps `courier` to cushioning (f), `member` to brand sticker (x), and `first_order` to coaster (y).
- **multi-select-gb02-r04**: Reinforces conditional additions for `first_order` (y) and `gift_wrap` (e).

## Execution Checklist
- **Always pack**: `a` (Tea), `b` (Cookies)  
- **Conditional packs**:  
  - `c` (Birthday card) if `birthday` is true  
  - `e` (Decorative ribbon) if `gift_wrap` is true  
  - `f` (Extra cushioning pad) if `courier` is true  
  - `x` (Brand sticker) if `member` is true  
  - `y` (Coaster) if `first_order` is true  
- **Seal** only when box contains exactly: `a`, `b`, `c`, `e`, `f`, `x`, `y` (no extras, no omissions).

## Cautions
- Assumes attribute-to-item mappings from retrieved skills; verify against current observation.
- Avoid combining with skills that conditionally add `a` or `b`.
- Ensure 12 calls are reserved for packing and sealing.
- If conflicts arise (e.g., `first_order` triggers `d` vs `y`), prioritize `y` based on higher relevance in retrieved skills.