# Gift Box Packing by Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on order attributes (birthday, member, courier) and seal the box.

## Possible Strategies
1. **Attribute Analysis**: Check `birthday`, `member`, and `courier` attributes to determine required items.
2. **Conditional Inclusion**:
   - Include **a (Tea)** and **b (Cookies)** if `member` is true.
   - Include **c (Birthday card)** if `birthday` is true.
   - Include **f (Extra cushioning pad)** if `courier` is true.
3. **Verification**: Ensure the box contains only the required items (no extras, no omissions).

## Retrieved Lessons
- **Conditional Item Inclusion**: Use `member` to include Tea and Cookies, `birthday` to include the Birthday card, and `courier` to include cushioning pad.
- **Courier-Specific Rule**: Courier delivery requires **f (Extra cushioning pad)** for protection during transit.
- **Exclusion Rules**: Exclude **e (Decorative ribbon)**, **x (Brand sticker)**, and **y (Coaster)** unless explicitly required by other attributes.

## Execution Checklist
- **Step 1**: Pack **a (Tea)** using `pack("a")` if `member` is true.
- **Step 2**: Pack **b (Cookies)** using `pack("b")` if `member` is true.
- **Step 3**: Pack **c (Birthday card)** using `pack("c")` if `birthday` is true.
- **Step 4**: Pack **f (Extra cushioning pad)** using `pack("f")` if `courier` is true.
- **Step 5**: Call `seal()` only when the box contains exactly the required items (a, b, c, f) and no others.

## Cautions
- **Attribute Priority**: Follow the fixed policy: `member` → `birthday` → `courier` for item inclusion.
- **No Extras**: Avoid adding items like **e**, **x**, or **y** unless explicitly required by other rules (not applicable here).
- **Sealing Condition**: Seal only after confirming the box contains exactly one unit of each required item. Do not seal prematurely.

Current observations and environment feedback always override this skill.