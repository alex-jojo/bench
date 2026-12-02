# Gift Box Packing by Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on order attributes (birthday, member, first_order, gift_wrap, courier) and seal the box.

## Possible Strategies
1. **Identify required items** using attribute-based rules from retrieved skills.
2. **Pack one unit** of each required item using `pack(item)`.
3. **Seal the box** with `seal()` after confirming no extra items are included.

## Retrieved Lessons
- **Conditional Item Inclusion**: 
  - `gift_wrap` = true → include **a (Tea)**, **b (Cookies)**, **e (Decorative ribbon)**.
  - `first_order` = true → include **d (Tasting sample)**.
  - `courier` = true → include **f (Extra cushioning pad)**.
- **Exclusion Rules**: 
  - **c (Birthday card)** is excluded unless `birthday` = true (not applicable here).
  - **x (Brand sticker)**, **y (Coaster)** are never required.

## Execution Checklist
1. **Check order attributes**: 
   - `gift_wrap` = true → pack **a**, **b**, **e**.
   - `first_order` = true → pack **d**.
   - `courier` = true → pack **f**.
2. **Pack items** in any order:
   - `pack("a")`
   - `pack("b")`
   - `pack("d")`
   - `pack("e")`
   - `pack("f")`
3. **Seal the box**:
   - `seal()` (ensure no extra items are present).

## Cautions
- **Avoid overpacking**: Only include items explicitly required by attributes.
- **No omissions**: Verify all required items are included (e.g., **a**, **b**, **d**, **e**, **f**).
- **Seal only once**: Reserve one call to finish and ensure the box contains exactly the required items.

Current observations and environment feedback always override this skill.