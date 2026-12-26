# Gift Box Packing for First Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which items to include in a gift box for a first-time customer order, ensuring exactly one unit of each required item is packed and sealed.

## Possible Strategies
1. **Identify required items** based on `first_order` being true:
   - Pack **a (Tea)** and **d (Tasting sample)** as per Profile-22 rules (multi-select-gb01-r11)
   - Avoid **b (Cookies)** since `member` is false
   - Exclude **c (Birthday card)** since `birthday` is false
   - Skip **e (Ribbon)** and **f (Padding)** since `gift_wrap` is false
   - Omit **x (Sticker)** and **y (Coaster)** as no conditions apply

2. **Pack items** in any order, ensuring only required items are included
3. **Seal** the box only after confirming exactly the required items are present

## Retrieved Lessons
- **Gift Box Packing Rules for Profile-22 (multi-select-gb01-r11)**: 
  - `a` (Tea) and `d` (Tasting sample) are required for `first_order` = true
  - `x` (Brand sticker) was incorrectly included in a previous attempt, confirming it's not required
  - `f` (Padding) is only required for `courier` = true (not applicable here)

- **Gift Box Packing by Attributes (gift-box-packing-by-attributes)**:
  - First-time customers require `a` (Tea) and `b` (Cookies) when `first_order` = true
  - However, `b` (Cookies) is excluded here due to `member` = false
  - `d` (Tasting sample) is always included in first-order profiles

## Execution Checklist
1. **Check order attributes**:
   - Confirm `first_order` = true
   - Verify `member`, `birthday`, `gift_wrap`, and `courier` are false

2. **Pack required items**:
   - Call `pack("a")` for Tea (required for first_order)
   - Call `pack("d")` for Tasting sample (required for first_order)
   - Skip all other items as they are not required for this profile

3. **Seal the box**:
   - Call `seal()` after confirming the box contains exactly `a` and `d`
   - Ensure no extra items are present

## Cautions
- **Avoid including unneeded items** like `x` (Brand sticker) or `b` (Cookies) that were incorrectly added in previous attempts
- **Do not add extra units** of required items - only one unit of each is needed
- **Reserve one call** for sealing - ensure 12 calls are available before finalizing
- **Verify box contents** before sealing to match the required items exactly

Current observations and environment feedback always override this skill.