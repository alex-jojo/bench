# Gift Box Conditional Packing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items based on order attributes when gift wrapping is requested, then pack exactly one unit of each required shelf item and seal the box.

## Possible Strategies
1. Analyze order attributes (birthday, member, first_order, gift_wrap, courier)
2. Apply conditional rules to identify required shelf items:
   - If `gift_wrap` is true → include **e (Decorative ribbon)**
   - If `birthday` is true → include **c (Birthday card)**
   - If `first_order` is true → include **d (Tasting sample)**
   - If `member` is true → include **a (Tea)** and **b (Cookies)**
   - If `courier` is true → include **f (Extra cushioning pad)**
3. Pack one unit of each required item
4. Seal the box with exactly the required items

## Retrieved Lessons
- **conditional-item-inclusion-based-on-order-attributes**: 
  - When `gift_wrap` is true, include **e (Decorative ribbon)** 
  - Exclude **f, x, y** unless explicitly required by other attributes
- **multi-select-gb12-r05**: 
  - Confirms **e (Decorative ribbon)** is included when `gift_wrap` is true
  - Excludes **c, e** when `gift_wrap` is false (reinforces inclusion logic)
- **multi-select-gb12-r15**: 
  - Validates **e** inclusion for `gift_wrap` = true
  - Confirms exclusion of **c, x, y** when not required

## Execution Checklist
1. **Verify attributes**: Confirm `gift_wrap` = true, others = false
2. **Pack required items**:
   - Call `pack("e")` for **Decorative ribbon**
3. **Seal box**:
   - Call `seal()` after confirming box contains exactly **e**
   - Ensure no other items are present (e.g., **a, b, c, d, f, x, y**)

## Cautions
- Only **e** is required for this profile (gift_wrap = true, others = false)
- Do not include **a, b, c, d, f, x, y** unless explicitly required by other attributes
- Reserve one call to seal the box (total calls: 12)
- Double-check that the box contains exactly one unit of each required item before sealing

Current observations and environment feedback always override this skill.