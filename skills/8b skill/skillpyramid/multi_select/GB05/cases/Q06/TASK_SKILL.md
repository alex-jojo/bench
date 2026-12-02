# Gift Box Attribute-Driven Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply attribute-driven item inclusion logic to pack exactly one unit of each required shelf item for gift wrapping, considering member status and gift wrap preferences.

## Possible Strategies
1. Evaluate order attributes: `gift_wrap=true`, `member=true`, `birthday=false`, `courier=false`
2. Use attribute-to-item mapping to determine required items:
   - `member=true` requires `x` (Brand sticker)
   - `gift_wrap=true` requires `e` (Decorative ribbon)
3. Exclude items not specified in the mapping (e.g., `y` is excluded per R01)
4. Pack exactly one unit of each required item
5. Seal the box with no extraneous items

## Retrieved Lessons
- **gift-box-packing-profile-02**: When `member=true`, explicitly add `x` (Brand sticker) to the box
- **gift-box-packing-rules**: `e` (Decorative ribbon) is required for gift wrapping
- **gift-box-packing-conditional**: `y` is excluded when `gift_wrap=false` but not explicitly excluded when `gift_wrap=true`

## Execution Checklist
- Confirm `gift_wrap=true` and `member=true` in order attributes
- Pack `x` (Brand sticker) for member status
- Pack `e` (Decorative ribbon) for gift wrapping
- Verify no other items are included (e.g., exclude `y` as per R01)
- Call `seal()` only when box contains exactly `x` and `e`

## Cautions
- Assumes `e` (Decorative ribbon) is required for gift wrapping
- Explicitly excludes `y` (Coaster) based on R01
- No evidence for `d` (Tasting sample) or `f` (Extra cushioning pad) in this profile
- Reserve one call to seal the box

Current observations and environment feedback always override this skill.